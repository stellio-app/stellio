#!/bin/bash
# ============================================================================
# Stellio — Installation pour Raspberry Pi / Linux (mode serveur headless)
# ============================================================================
#
# Astuce Raspberry Pi à faible RAM : l'installation des dépendances Python peut
# échouer faute de mémoire. Augmentez alors le swap (CONF_SWAPSIZE=2048 dans
# /etc/dphys-swapfile, puis `sudo dphys-swapfile setup && sudo dphys-swapfile swapon`)
# et relancez ce script.

set -e

STELLIO_REPO="https://github.com/stellio-app/stellio.git"
STELLIO_REF="${STELLIO_REF:-}"
STELLIO_DIR="${STELLIO_DIR:-$HOME/stellio}"
STELLIO_DATA_DIR="${STELLIO_DATA_DIR:-$HOME/.stellio}"
SERVICE_NAME="stellio"
SERVICE_FILE="/etc/systemd/system/${SERVICE_NAME}.service"
STELLIO_PORT="${STELLIO_PORT:-5000}"

bold()  { echo -e "\033[1m$1\033[0m"; }
info()  { echo -e "→ $1"; }
ok()    { echo -e "\033[32m✅ $1\033[0m"; }
warn()  { echo -e "\033[33m⚠️  $1\033[0m"; }
err()   { echo -e "\033[31m❌ $1\033[0m"; }

# Tout le script est dans un bloc { ... } : bash le lit en entier avant de l'exécuter, donc la mise à jour
# du dépôt (git reset ci-dessous) ne peut pas le corrompre pendant qu'il tourne (update-stellio).
{
bold "=== Installation de Stellio pour Raspberry Pi / Linux ==="
echo ""

# ----------------------------------------------------------------------------
# 0. Vérifications préalables
# ----------------------------------------------------------------------------
if [ "$(id -u)" -eq 0 ]; then
    err "Ne lancez pas ce script en root/sudo directement."
    echo "   Lancez-le avec votre utilisateur normal — il demandera sudo lui-même si besoin :"
    echo "   ./install-pi.sh"
    exit 1
fi

if ! command -v sudo &> /dev/null; then
    err "sudo est requis mais introuvable sur ce système."
    exit 1
fi

TOTAL_RAM_MB=$(free -m | awk '/^Mem:/{print $2}')
if [ -n "$TOTAL_RAM_MB" ] && [ "$TOTAL_RAM_MB" -lt 1500 ]; then
    warn "RAM détectée : ${TOTAL_RAM_MB} Mo. Sur un Pi 3 ou similaire, l'installation des"
    warn "dépendances Python peut être lente. Si elle échoue, augmentez le swap (voir"
    warn "commentaire dans ce script) puis relancez ./install-pi.sh."
    echo ""
fi

# ----------------------------------------------------------------------------
# 1. Dépendances système
# ----------------------------------------------------------------------------
info "Installation des dépendances système (peut prendre plusieurs minutes)..."
sudo apt-get update
sudo apt-get install -y \
    git curl \
    python3 python3-venv python3-pip python3-dev \
    build-essential \
    ffmpeg \
    libjpeg-dev zlib1g-dev libpng-dev \
    libatlas-base-dev libopenblas-dev \
    libgl1-mesa-dev libosmesa6-dev libegl1

ok "Dépendances système installées."
echo ""

# unrar : Stellio a besoin du VRAI unrar (freeware RARLAB, archives RAR5 comprises).
# Il se trouve dans la section "non-free" de Debian / Raspberry Pi OS et dans "multiverse" d'Ubuntu.
# unrar-free (outil différent) n'est qu'un repli : il ne lit pas les archives RAR5.
info "Installation de unrar (extraction des archives .rar)..."
if sudo apt-get install -y unrar; then
    ok "unrar installé."
else
    warn "Le paquet 'unrar' est introuvable (section non-free / multiverse non activée ?)."
    warn "Repli sur 'unrar-free' : l'extraction des archives RAR5 ne sera PAS prise en charge."
    warn "Pour avoir le vrai unrar : activez 'non-free' (Debian / Raspberry Pi OS) ou 'multiverse'"
    warn "(Ubuntu), puis relancez ./install-pi.sh."
    if ! sudo apt-get install -y unrar-free; then
        warn "unrar-free n'a pas pu être installé non plus : les archives .rar ne pourront pas être extraites."
    fi
fi
echo ""

# ----------------------------------------------------------------------------
# 1b. Garde-fou de mise à jour : sauvegarde avant, vérification après, retour arrière si ça ne démarre pas
# ----------------------------------------------------------------------------
UPDATING=false
UPDATE_DONE=false
ROLLED_BACK=false
PREV_COMMIT=""
PREV_VERSION=""
NEW_VERSION=""
GUARD_BACKUP=""
STEP="préparation"

wait_healthy() {
    local i max=$(( ${1:-300} / 3 ))
    for i in $(seq 1 "$max"); do
        sleep 3
        if sudo systemctl is-active --quiet "$SERVICE_NAME" \
            && curl -fsS -m 3 -o /dev/null "http://127.0.0.1:${STELLIO_PORT}/api/ping" 2>/dev/null; then
            return 0
        fi
    done
    return 1
}

extract_cause() {
    local out
    out=$(sudo journalctl -u "$SERVICE_NAME" -n 300 --no-pager -o cat 2>/dev/null \
        | awk '/Traceback \(most recent call last\)/{buf=""} {buf=buf $0 "\n"} END{printf "%s", buf}' | tail -n 14)
    if [ -z "$out" ] || ! echo "$out" | grep -qE 'Error|Exception'; then
        out=$(sudo journalctl -u "$SERVICE_NAME" -n 300 --no-pager -o cat 2>/dev/null \
            | grep -E 'Error|Exception|CRITICAL|Traceback|ModuleNotFound|ImportError' | tail -n 8)
    fi
    echo "$out"
}

write_failure_report() {
    mkdir -p "$STELLIO_DATA_DIR"
    python3 - "$STELLIO_DATA_DIR/update-failed.json" "$1" "$2" "$PREV_VERSION" "$NEW_VERSION" "$3" <<'PY' || true
import json, sys, time
path, reason, detail, old, new, restored = sys.argv[1:7]
with open(path, 'w', encoding='utf-8') as fh:
    json.dump({'time': time.strftime('%Y-%m-%d %H:%M:%S'), 'reason': reason, 'detail': detail[-3500:],
               'from_version': old, 'to_version': new, 'restored': restored == 'yes', 'source': 'install-pi'},
              fh, ensure_ascii=False, indent=2)
PY
}

backup_before_update() {
    GUARD_BACKUP="$STELLIO_DATA_DIR/update-backups/$(date +%Y%m%d-%H%M%S)-${PREV_VERSION:-precedente}-git"
    mkdir -p "$GUARD_BACKUP"
    printf '%s\n' "$PREV_COMMIT" > "$GUARD_BACKUP/commit.txt"
    git show "$PREV_COMMIT:requirements.txt" > "$GUARD_BACKUP/requirements.txt" 2>/dev/null || true
    if [ -f "$STELLIO_DATA_DIR/stellio.db" ]; then
        python3 - "$STELLIO_DATA_DIR/stellio.db" "$GUARD_BACKUP/stellio.db" <<'PY'
import sqlite3, sys
src = sqlite3.connect(sys.argv[1], timeout=30)
dst = sqlite3.connect(sys.argv[2])
src.backup(dst)
dst.close()
src.close()
PY
    fi
    ls -1dt "$STELLIO_DATA_DIR"/update-backups/*-git 2>/dev/null | tail -n +4 | xargs -r rm -rf
}

drop_backup_after_success() {
    case "$GUARD_BACKUP" in
        "$STELLIO_DATA_DIR"/update-backups/*-git) rm -rf "$GUARD_BACKUP" ;;
    esac
}

rollback_update() {
    local reason="$1" detail="$2" restored=yes
    ROLLED_BACK=true
    echo ""
    err "La mise à jour a échoué : retour à la version précédente (${PREV_VERSION:-inconnue})..."
    cd "$STELLIO_DIR" || true
    sudo systemctl stop "$SERVICE_NAME" 2>/dev/null || true
    if ! git reset --hard "$PREV_COMMIT" >/dev/null 2>&1; then restored=no; fi
    if [ -s "$GUARD_BACKUP/requirements.txt" ] && [ -x "$STELLIO_DIR/venv/bin/pip" ]; then
        "$STELLIO_DIR/venv/bin/pip" install -r "$GUARD_BACKUP/requirements.txt" --quiet >/dev/null 2>&1 || warn "Les dépendances Python précédentes n'ont pas pu être réinstallées."
    fi
    if [ -f "$GUARD_BACKUP/stellio.db" ]; then
        if [ -f "$STELLIO_DATA_DIR/stellio.db" ]; then cp -f "$STELLIO_DATA_DIR/stellio.db" "$STELLIO_DATA_DIR/stellio.db.failed-$(date +%Y%m%d-%H%M%S)" 2>/dev/null || true; fi
        rm -f "$STELLIO_DATA_DIR/stellio.db-wal" "$STELLIO_DATA_DIR/stellio.db-shm"
        cp -f "$GUARD_BACKUP/stellio.db" "$STELLIO_DATA_DIR/stellio.db" || restored=no
    fi
    sudo systemctl start "$SERVICE_NAME" 2>/dev/null || true
    if [ "$restored" = yes ] && ! wait_healthy 120; then
        restored=no
        detail="${detail}"$'\n'"(la version précédente ne répond pas non plus)"
    fi
    write_failure_report "$reason" "$detail" "$restored"
    echo ""
    if [ "$restored" = yes ]; then
        warn "Version ${PREV_VERSION:-précédente} restaurée, vos données sont intactes (sauvegarde : $GUARD_BACKUP)."
    else
        err "Le retour arrière n'est pas complet. Sauvegarde : $GUARD_BACKUP"
    fi
    bold "Cause de l'échec :"
    echo "${detail:-aucun détail disponible}" | sed 's/^/   /'
    echo ""
    if [ "$restored" = yes ]; then return 0; fi
    return 1
}

guard_exit() {
    local rc=$?
    if [ "$rc" -ne 0 ] && [ "$UPDATING" = true ] && [ "$UPDATE_DONE" != true ] && [ "$ROLLED_BACK" != true ]; then
        trap - EXIT
        rollback_update "install_failed" "Le script s'est arrêté (code $rc) à l'étape : $STEP" || exit 4
        exit 3
    fi
}
trap guard_exit EXIT

# ----------------------------------------------------------------------------
# 2. Récupération / mise à jour du code source
# ----------------------------------------------------------------------------
resolve_ref() {
    if [ -n "$STELLIO_REF" ]; then echo "$STELLIO_REF"; return; fi
    local tag
    tag=$(git ls-remote --tags --refs --sort=-v:refname "$STELLIO_REPO" 'v*' 2>/dev/null | awk 'NR==1 {sub("refs/tags/", "", $2); print $2}')
    echo "${tag:-main}"
}

if [ -d "$STELLIO_DIR/.git" ]; then
    info "Dépôt existant détecté dans $STELLIO_DIR — mise à jour..."
    cd "$STELLIO_DIR"
    foreign=$(find "$STELLIO_DIR" -not -user "$(id -un)" -print -quit 2>/dev/null || true)
    if [ -n "$foreign" ]; then
        warn "Des fichiers de $STELLIO_DIR n'appartiennent pas à $(id -un) (ex. : $foreign) — correction des droits..."
        if ! sudo chown -R "$(id -un):$(id -gn)" "$STELLIO_DIR"; then
            err "Impossible de corriger les droits. Lancez en root : chown -R $(id -un):$(id -gn) $STELLIO_DIR"
            exit 1
        fi
    fi
    STEP="récupération du code"
    PREV_COMMIT=$(git rev-parse HEAD 2>/dev/null || true)
    PREV_VERSION=$(sed -n 's/^CURRENT_VERSION = "\(.*\)"/\1/p' main.py 2>/dev/null | head -n 1)
    if [ -n "$PREV_COMMIT" ]; then
        info "Sauvegarde avant mise à jour (version ${PREV_VERSION:-inconnue} + base de données)..."
        if ! backup_before_update; then
            err "Sauvegarde impossible : mise à jour annulée, rien n'a été modifié."
            exit 1
        fi
        UPDATING=true
        ok "Sauvegarde : $GUARD_BACKUP"
    fi
    git fetch --tags --force origin
    TARGET_REF=$(resolve_ref)
    if [ "$TARGET_REF" = "main" ]; then TARGET="origin/main"; else TARGET="$TARGET_REF"; fi
    if [ -n "$(git status --porcelain 2>/dev/null)" ]; then
        BACKUP="$STELLIO_DIR/../stellio-local-changes-$(date +%Y%m%d-%H%M%S)"
        git diff HEAD > "$BACKUP.patch" 2>/dev/null || true
        git ls-files --others --exclude-standard > "$BACKUP.untracked.txt" 2>/dev/null || true
        warn "Modifications locales détectées : sauvegardées dans $BACKUP.patch (fichiers non suivis listés dans $BACKUP.untracked.txt)."
    fi
    git reset --hard "$TARGET"
    git clean -fd
    NEW_VERSION=$(sed -n 's/^CURRENT_VERSION = "\(.*\)"/\1/p' main.py 2>/dev/null | head -n 1)
    info "Version installée : $TARGET_REF"
else
    info "Clonage du dépôt Stellio dans $STELLIO_DIR..."
    git clone "$STELLIO_REPO" "$STELLIO_DIR"
    cd "$STELLIO_DIR"
    TARGET_REF=$(resolve_ref)
    git checkout --quiet "$TARGET_REF" 2>/dev/null || TARGET_REF="main"
    info "Version installée : $TARGET_REF"
fi
ok "Code source à jour."
echo ""

# ----------------------------------------------------------------------------
# 3. Environnement virtuel Python dédié
# ----------------------------------------------------------------------------
STEP="environnement Python"
info "Préparation de l'environnement virtuel Python..."
if [ ! -d "$STELLIO_DIR/venv" ]; then
    python3 -m venv "$STELLIO_DIR/venv"
fi
# shellcheck disable=SC1091
source "$STELLIO_DIR/venv/bin/activate"
pip install --upgrade pip --quiet

info "Installation des dépendances Python (peut être long sur Raspberry Pi)..."
if ! pip install -r requirements.txt; then
    warn "Certaines dépendances ont échoué à l'installation ici."
    warn "Ce n'est pas forcément bloquant : Stellio tente de les corriger tout seul"
    warn "au démarrage (check_deps.py). S'il échoue aussi, relancez ce script après"
    warn "avoir augmenté le swap (voir en haut de ce script)."
fi
deactivate
ok "Environnement Python prêt."
echo ""

# ----------------------------------------------------------------------------
# 4. Dossier de données (séparé du code, jamais touché par une mise à jour)
# ----------------------------------------------------------------------------
mkdir -p "$STELLIO_DATA_DIR"
ok "Dossier de données : $STELLIO_DATA_DIR"
echo ""

# ----------------------------------------------------------------------------
# 5. Service systemd
# ----------------------------------------------------------------------------
STEP="service systemd"
info "Configuration du service systemd..."
sudo tee "$SERVICE_FILE" > /dev/null <<EOF
[Unit]
Description=Stellio - Gestionnaire de fichiers 3D
After=network-online.target
Wants=network-online.target
# Ne jamais renoncer : sans cela, systemd abandonne apres 5 plantages en 10 s et Stellio reste arrete
StartLimitIntervalSec=0

[Service]
Type=simple
User=$USER
WorkingDirectory=$STELLIO_DIR
Environment="STELLIO_HEADLESS=1"
Environment="STELLIO_DATA_DIR=$STELLIO_DATA_DIR"
Environment="STELLIO_PORT=$STELLIO_PORT"
ExecStart=$STELLIO_DIR/venv/bin/python3 $STELLIO_DIR/main.py
Restart=always
RestartSec=5
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable "$SERVICE_NAME"
sudo systemctl restart "$SERVICE_NAME"
ok "Service systemd '$SERVICE_NAME' configuré et démarré."
echo ""

# ----------------------------------------------------------------------------
# 5b. Garde-fous : Stellio reste joignable et ne sature pas la machine
#     (conteneur LXC Proxmox, Raspberry Pi, serveur Linux)
# ----------------------------------------------------------------------------
info "Mise en place des garde-fous (surveillance, limites de ressources, journaux)..."
GUARD_OK=true
sudo mkdir -p "/etc/systemd/system/${SERVICE_NAME}.service.d" || GUARD_OK=false

# a) Limites du service : en cas de manque de mémoire, c'est Stellio qui est sacrifié, pas tout le conteneur
sudo tee "/etc/systemd/system/${SERVICE_NAME}.service.d/guard.conf" > /dev/null <<'EOF' || GUARD_OK=false
[Service]
OOMScoreAdjust=300
TasksMax=512
LimitNOFILE=8192
TimeoutStopSec=20
EOF

# b) Plafonds CPU / RAM (sauf si le script LXC les a déjà posés : on ne les écrase jamais)
LIMITS_FILE="/etc/systemd/system/${SERVICE_NAME}.service.d/limits.conf"
if [ ! -f "$LIMITS_FILE" ]; then
    MEM_MB=$(awk '/MemTotal/ {print int($2/1024)}' /proc/meminfo)
    NB_CPU=$(nproc 2>/dev/null || echo 1)
    if [ -n "$MEM_MB" ] && [ "$MEM_MB" -gt 0 ]; then
        sudo tee "$LIMITS_FILE" > /dev/null <<EOF || GUARD_OK=false
# stellio-auto-limits : suit la RAM du conteneur (le surveillant ajuste ces deux plafonds si elle change) ; supprimez cette ligne pour garder vos valeurs
[Service]
Nice=10
CPUWeight=50
MemoryHigh=$((MEM_MB * 75 / 100))M
MemoryMax=$((MEM_MB * 85 / 100))M
CPUQuota=$((NB_CPU * 75))%
EOF
    fi
fi

# c) Journaux : ils ne doivent jamais remplir le disque du conteneur
sudo mkdir -p /etc/systemd/journald.conf.d || GUARD_OK=false
sudo tee /etc/systemd/journald.conf.d/stellio.conf > /dev/null <<'EOF' || GUARD_OK=false
[Journal]
SystemMaxUse=100M
RuntimeMaxUse=50M
MaxRetentionSec=2week
EOF
sudo systemctl restart systemd-journald 2>/dev/null || true

# d) Surveillance : toutes les minutes, vérifie le réseau, le disque et la réponse de Stellio
echo "STELLIO_PORT=$STELLIO_PORT" | sudo tee /etc/default/stellio-watchdog > /dev/null || GUARD_OK=false
sudo tee /usr/local/bin/stellio-watchdog > /dev/null <<'EOF' || GUARD_OK=false
#!/bin/bash
# Surveillance de Stellio (lancée chaque minute par stellio-watchdog.timer).
SVC=stellio
STATE=/run/stellio-watchdog
mkdir -p "$STATE"
[ -r /etc/default/stellio-watchdog ] && . /etc/default/stellio-watchdog
[ -r /etc/stellio-lxc.conf ] && . /etc/stellio-lxc.conf
PORT="${STELLIO_PORT:-5000}"

log()   { logger -t stellio-watchdog "$*"; }
bump()  { local n=$(( $(cat "$STATE/$1" 2>/dev/null || echo 0) + 1 )); echo "$n" > "$STATE/$1"; echo "$n"; }
reset() { rm -f "$STATE/$1"; }

# 0. Plafonds mémoire : ils suivent la RAM du conteneur (ex. passage de 2 à 4 Go dans Proxmox) sans rien refaire à la main.
#    On ne modifie que le fichier généré par Stellio (repère « stellio-auto-limits », ou rapport MemoryHigh/MemoryMax d'origine) ;
#    un réglage fait à la main est respecté.
LIM="${LIM_FILE:-/etc/systemd/system/${SVC}.service.d/limits.conf}"
MEMINFO="${MEMINFO_FILE:-/proc/meminfo}"
if [ -f "$LIM" ]; then
    MEM=$(awk '/MemTotal/ {print int($2/1024)}' "$MEMINFO" 2>/dev/null)
    HI=$(sed -n 's/^MemoryHigh=\([0-9][0-9]*\)M$/\1/p' "$LIM" | head -1)
    MX=$(sed -n 's/^MemoryMax=\([0-9][0-9]*\)M$/\1/p' "$LIM" | head -1)
    if [ -n "$MEM" ] && [ "$MEM" -gt 0 ] && [ -n "$HI" ] && [ -n "$MX" ] && [ "$MX" -gt 0 ]; then
        AUTO=false
        grep -q '^# stellio-auto-limits' "$LIM" && AUTO=true
        RATIO=$((HI * 100 / MX))
        if [ "$AUTO" = false ] && [ "$RATIO" -ge 87 ] && [ "$RATIO" -le 89 ]; then AUTO=true; fi
        WANT_HI=$((MEM * 75 / 100)); WANT_MX=$((MEM * 85 / 100))
        DIFF=$((MX > WANT_MX ? MX - WANT_MX : WANT_MX - MX))
        if [ "$AUTO" = true ] && [ $((DIFF * 100 / WANT_MX)) -gt 3 ]; then
            sed -i -e "s/^MemoryHigh=.*/MemoryHigh=${WANT_HI}M/" -e "s/^MemoryMax=.*/MemoryMax=${WANT_MX}M/" "$LIM"
            grep -q '^# stellio-auto-limits' "$LIM" || sed -i '1i # stellio-auto-limits' "$LIM"
            systemctl daemon-reload 2>/dev/null
            log "RAM du conteneur : ${MEM} Mo -> plafonds du service ajustes (MemoryHigh=${WANT_HI}M, MemoryMax=${WANT_MX}M)"
        fi
    fi
fi

# 1. Réseau : plus d'adresse IP (bail DHCP perdu, interface tombée) -> on relance le réseau
if [ -z "$(hostname -I 2>/dev/null | tr -d ' ')" ]; then
    if [ "$(bump net)" -ge 2 ]; then
        log "aucune adresse IP : relance du reseau"
        systemctl restart systemd-networkd 2>/dev/null || systemctl restart networking 2>/dev/null
        reset net
    fi
else
    reset net
fi

# 2. Disque : presque plein -> on libère ce qui peut l'être sans toucher aux données de Stellio
FREE_MB=$(df -Pm / 2>/dev/null | awk 'NR==2 {print $4}')
if [ -n "$FREE_MB" ] && [ "$FREE_MB" -lt 300 ]; then
    if [ "$(bump disk)" -eq 1 ]; then log "disque presque plein (${FREE_MB} Mo libres) : nettoyage des journaux et du cache apt"; fi
    journalctl --vacuum-size=20M >/dev/null 2>&1
    apt-get clean >/dev/null 2>&1
else
    reset disk
fi

# 3. Service arrêté (plantage, arrêt par le noyau) -> redémarrage
if ! systemctl is-active --quiet "$SVC"; then
    log "service arrete : demarrage"
    systemctl reset-failed "$SVC" 2>/dev/null
    systemctl start "$SVC"
    reset ping
    exit 0
fi

# 4. Service actif mais figé : on laisse 3 minutes de grâce après un démarrage (premier scan, dépendances)
PID=$(systemctl show -p MainPID --value "$SVC" 2>/dev/null)
AGE=$(ps -o etimes= -p "$PID" 2>/dev/null | tr -d ' ')
if [ -n "$AGE" ] && [ "$AGE" -lt 180 ]; then exit 0; fi

busy() {
    local a b
    a=$(awk '{print $14+$15}' "/proc/$1/stat" 2>/dev/null)
    [ -n "$a" ] || return 1
    sleep 2
    b=$(awk '{print $14+$15}' "/proc/$1/stat" 2>/dev/null)
    [ -n "$b" ] && [ $((b - a)) -ge 40 ]
}

if curl -fs -m 30 -o /dev/null "http://127.0.0.1:${PORT}/api/ping"; then
    reset ping
else
    N=$(bump ping)
    LIMIT=3
    if busy "$PID"; then LIMIT=10; fi
    log "Stellio ne repond pas ($N/$LIMIT)"
    if [ "$N" -ge "$LIMIT" ]; then
        log "Stellio ne repond plus : redemarrage"
        systemctl restart "$SVC"
        reset ping
    fi
fi
EOF
sudo chmod +x /usr/local/bin/stellio-watchdog || GUARD_OK=false

sudo tee /etc/systemd/system/stellio-watchdog.service > /dev/null <<'EOF' || GUARD_OK=false
[Unit]
Description=Surveillance de Stellio (joignabilité, réseau, disque)

[Service]
Type=oneshot
ExecStart=/usr/local/bin/stellio-watchdog
TimeoutStartSec=90
EOF
sudo tee /etc/systemd/system/stellio-watchdog.timer > /dev/null <<'EOF' || GUARD_OK=false
[Unit]
Description=Surveillance de Stellio toutes les minutes

[Timer]
OnBootSec=3min
OnUnitActiveSec=1min
AccuracySec=10s

[Install]
WantedBy=timers.target
EOF

if [ "$GUARD_OK" = true ]; then
    sudo systemctl daemon-reload
    sudo systemctl enable --now stellio-watchdog.timer
    sudo systemctl restart "$SERVICE_NAME"
    ok "Garde-fous actifs (surveillance toutes les minutes, limites CPU/RAM, journaux plafonnés)."
else
    warn "Les garde-fous n'ont pas pu être entièrement installés. Stellio fonctionne quand même ; relancez ./install-pi.sh pour réessayer."
fi
echo ""

# ----------------------------------------------------------------------------
# 6. Vérification
# ----------------------------------------------------------------------------
STEP="vérification du démarrage"
STARTED=false
if [ "$UPDATING" = true ]; then
    info "Vérification que la nouvelle version répond (jusqu'à 5 minutes)..."
    if wait_healthy 300; then
        STARTED=true
        UPDATE_DONE=true
        drop_backup_after_success
        info "La mise à jour a réussi : la sauvegarde temporaire a été supprimée."
    else
        CAUSE=$(extract_cause)
        if [ -z "$CAUSE" ]; then CAUSE="Stellio ne répond pas sur le port ${STELLIO_PORT} après la mise à jour (aucune erreur dans les journaux)."; fi
        if rollback_update "health_failed" "$CAUSE"; then exit 3; fi
        exit 4
    fi
else
    info "Vérification du démarrage (jusqu'à 30s, le premier lancement scanne les dépendances)..."
    for _ in $(seq 1 15); do
        sleep 2
        if sudo systemctl is-active --quiet "$SERVICE_NAME"; then
            STARTED=true
            break
        fi
    done
fi

echo ""
if [ "$STARTED" = true ]; then
    IP_ADDR=$(hostname -I | awk '{print $1}')
    ok "Stellio est installé et démarré !"
    echo ""
    bold "  Accès : http://${IP_ADDR}:${STELLIO_PORT}"
    echo ""
    echo "Commandes utiles :"
    echo "  sudo systemctl status $SERVICE_NAME      # Statut du service"
    echo "  sudo systemctl restart $SERVICE_NAME     # Redémarrer manuellement"
    echo "  sudo journalctl -u $SERVICE_NAME -f      # Suivre les logs en direct"
    echo "  sudo journalctl -t stellio-watchdog      # Interventions de la surveillance automatique"
    echo ""
    echo "Pour mettre à jour Stellio plus tard, relancez simplement ce script :"
    echo "  ./install-pi.sh"
else
    err "Le service ne semble pas actif. Consultez les logs pour comprendre pourquoi :"
    echo "  sudo journalctl -u $SERVICE_NAME -n 80 --no-pager"
    exit 1
fi
exit 0
}
