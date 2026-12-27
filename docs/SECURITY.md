# Sécurité / Security

## Protections intégrées / Built-in protections
- Connexion obligatoire sur toute l'API (seules quelques routes publiques : `/api/ping`, `/api/auth/*`…) · Login required on the whole API
- Blocage des tentatives de connexion répétées (par identifiant) · Login rate limiting
- Jeton CSRF sur toutes les écritures (`X-CSRF-Token`) · CSRF token on every write
- Chemins limités aux sources configurées (anti `../`) · Paths restricted to configured sources
- Cookies `HttpOnly` + `SameSite=Lax`, en-têtes `X-Frame-Options`, `nosniff`, CSP · Hardened cookies and headers

## Ajouts 1.1.7 / Added in 1.1.7
- **Sessions** : liste des appareils connectés, révocation (coupure à la requête suivante, 15 s au plus) · Active-session list and revocation
- **Plugins** : processus séparé, environnement nettoyé, 10 s, 512 Mo ; catalogue https public + SHA-256 obligatoire ; 1.1.8 : signature Ed25519 (si une clé de confiance est configurée), audit automatique avant installation, et **sous Linux uniquement** fichiers (Landlock) et réseau (seccomp) restreints par le noyau — sous Windows/macOS les permissions restent déclaratives · Plugins are separate processes with mandatory SHA-256, Ed25519 signatures (when a trusted key is configured), a pre-install code audit, and kernel-enforced file (Landlock) and network (seccomp) limits **on Linux only**; on Windows/macOS permissions are declarative
- **Rôles** (admin / gestionnaire / opérateur / utilisateur simple / invité) et permissions par imprimante, projet, dossier · Roles and fine-grained permissions
- **Journal d'audit** : adresse IP et acteur masqués pour les invités · Audit log hides IP and actor from guests
- **Archive G-code** et **plateau** : réservés au propriétaire (le démo n'y accède pas) · Owner-only

## Mettre Stellio derrière HTTPS (édition serveur) / Serving Stellio over HTTPS
Ne publiez jamais Stellio en HTTP simple sur Internet. / Never expose plain HTTP to the Internet.

**Option 1 — Caddy (certificat automatique / automatic certificate)**
```
stellio.example.com {
    reverse_proxy 127.0.0.1:5000
}
```

**Option 2 — Cloudflare Tunnel** : `cloudflared tunnel --url http://127.0.0.1:5000` (ou tunnel nommé / or a named tunnel).

Puis, dans l'environnement de Stellio / then in Stellio's environment:
```
STELLIO_COOKIE_SECURE=1
```
Le cookie de session ne voyage alors qu'en HTTPS ; l'en-tête HSTS est ajouté automatiquement quand le proxy envoie `X-Forwarded-Proto: https`.
The session cookie then travels over HTTPS only; HSTS is added automatically when the proxy sends `X-Forwarded-Proto: https`.

## Signaler une faille / Reporting a vulnerability
Ouvrez un signalement privé : onglet **Security → Report a vulnerability** du dépôt GitHub (pas d'issue publique).
Open a private report: **Security → Report a vulnerability** on the GitHub repository (no public issue).

## Ajouts 1.3.2 / Added in 1.3.2
- **Secrets enregistrés** : chiffrement AES-256-GCM (authentifié, nonce aléatoire par valeur, format `v2:`) ; l'ancien format AES-CFB reste lisible et est converti au démarrage après une copie de la base (`stellio.db.avant-gcm`) · Stored secrets: authenticated AES-256-GCM; legacy AES-CFB still readable and converted at startup after a database copy
- **Mots de passe** : scrypt (N=2^15, r=8, p=2) ; les anciens hash PBKDF2 et SHA-256 sont acceptés puis remplacés à la prochaine connexion · Passwords: scrypt; legacy hashes accepted then replaced at next sign-in
- **Limites connues / Known limits** : CSP avec `unsafe-inline` ; cookie `Secure` selon `STELLIO_COOKIE_SECURE` ; clé de chiffrement stockée dans le dossier de données (`encryption.key`) · CSP allows `unsafe-inline`; `Secure` cookie depends on `STELLIO_COOKIE_SECURE`; encryption key lives in the data folder

## Ajouts 1.3.8 / Added in 1.3.8
- **Chemins** : un chemin réseau (SMB) contenant `..`, un chemin avec octet nul et, sous Linux, une casse différente de celle de la source sont refusés ; les liens symboliques sortant d'une source l'étaient déjà (tests : `tests/test_v138_path_confinement.py`) · Network paths with `..`, null bytes and (on Linux) a different letter case are refused; symlinks leaving a source already were
- **CSP à l'essai** : `STELLIO_CSP_REPORT_ONLY=1` ajoute un en-tête `Content-Security-Policy-Report-Only` sans `unsafe-inline` ni `connect-src` ouvert ; les rapports arrivent sur `/api/csp-report` (session requise, 30 lignes de journal par minute au plus). La politique appliquée ne change pas · Opt-in report-only CSP; the enforced policy is unchanged
- **Dépendances** : `constraints.txt` (versions exactes, Python 3.11) ; `pip install -r requirements.txt -c constraints.txt` ; workflow `security` (forme du fichier, installation à blanc, `pip-audit`, chaque lundi) ; Dependabot ; workflow `sbom` (CycloneDX joint à la release) · Pinned versions, weekly CVE audit, SBOM. Les empreintes (hashes) ne sont pas incluses : un verrouillage par hash demande un fichier par plateforme · Hashes are not included (one lock file per platform would be needed)
- **Pas encore fait / Not done yet** : signature de `SHA256SUMS.txt` (Linux), retrait de `unsafe-inline` (la CSP appliquée l'autorise toujours), tests de concurrence et de charge automatisés, course entre validation et utilisation (TOCTOU) sur les opérations de fichiers

## Ajouts 1.3.8 (suite) / Added in 1.3.8 (continued) (suite à un audit externe, vérifié dans le code)
- **Mise à jour** : `/api/update/download` et `/api/update/install` sont réservées au compte propriétaire sur l'édition serveur (le premier compte non invité) ; l'adresse vient de la release GitHub lue par le serveur (hôtes `github.com` / `githubusercontent.com`, https), jamais du client ; le fichier est stocké dans `DATA_DIR/updates` (0700), plafonné à 1,5 Go ; l'installation n'accepte qu'un fichier téléchargé par ce gestionnaire, par le même compte, et revérifie son SHA-256 juste avant · Update routes: owner-only on the server edition, server-chosen URL, private download folder, size cap, install only of the manager's own download with SHA-256 re-check
- **Inscriptions** : sur l'édition serveur, `POST /api/auth/register` répond 403 `registration_closed` dès qu'un compte non invité existe ; `STELLIO_ALLOW_REGISTRATION=1` les rouvre · Sign-ups closed once an account exists on the server edition
- **Archives** : 8 Go maximum par fichier décompressé, taux de compression maximal 2000 (au-delà de 256 Mo), entrées TAR périphérique/FIFO refusées · Per-file cap, compression-ratio cap, special TAR entries refused
- **Comptes créés par le propriétaire** : `must_change_password=1` ; tant que le mot de passe provisoire n'est pas remplacé (`POST /api/auth/first-login`, 10 caractères min., différent du provisoire), toute autre route `/api/` répond 403 `password_change_required` ; un nouveau code de récupération est généré · Accounts created by the owner must replace the temporary password and recovery code at first sign-in
- **Mots de passe** : minimum 10 caractères pour les nouveaux mots de passe · Minimum 10 characters for new passwords
- **Toujours à faire / Still to do** : signature Ed25519 des mises à jour (nécessite votre clé de signature), SHA-256 obligatoire (la release ne le publie pas toujours : sans empreinte, seule l'origine HTTPS GitHub protège), révocation des sessions après changement de mot de passe (à vérifier), isolation des plugins sous Windows/macOS


## Ajouts 1.4.7 / Added in 1.4.7 (suite à l'audit 1.4.6, constats de gravité moyenne)
- **Exposition réseau (S-01)** : sur Windows et macOS, une nouvelle installation écoute uniquement `127.0.0.1` ; **Paramètres › Démarrage › Accès depuis le réseau local** (clé `lan_access`) ouvre Stellio à un téléphone ou à un autre appareil, au prochain démarrage. Les installations existantes gardent l'accès réseau (réglage activé d'office). L'édition serveur (Linux, Raspberry Pi, Docker) écoute toujours `0.0.0.0` ; `STELLIO_BIND` (par exemple `127.0.0.1` derrière un proxy inverse) reste prioritaire dans tous les cas. · On Windows/macOS a new install listens on `127.0.0.1` only; the *Access from the local network* setting opens it to other devices at the next start. Existing installs keep network access. The server edition still listens on `0.0.0.0`; `STELLIO_BIND` always wins.
- **Question secrète (S-02)** : `GET /api/auth/security-question` répond toujours 200 : un identifiant inconnu (ou sans question) reçoit une question de remplacement stable, dérivée de la clé secrète de l'application, donc indiscernable d'un compte réel à question prédéfinie (limite connue : un compte à question personnalisée reste reconnaissable, son texte ne pouvant pas être imité) ; limitation par adresse IP (20 demandes / 5 min, réponse 429). · The endpoint no longer reveals whether an account exists and is rate-limited per IP.
- **CSP (S-03)** : ajout de `form-action 'self'` et de l'en-tête `Permissions-Policy` (caméra, micro, géolocalisation, paiement, USB refusés). Mode strict facultatif `STELLIO_CSP_STRICT=1` : images, connexions et médias limités à l'application (`connect-src 'self' ws: wss: blob: data:`, `img-src` en https seulement). **Contrepartie** : le navigateur ne peut plus joindre directement une adresse `http://` externe (imprimante Klipper ou autre appareil du réseau local) ; à n'activer que si vous n'en avez pas besoin. `'unsafe-inline'` reste présent dans la politique appliquée (retrait = chantier distinct, voir « Pas encore fait »). · Optional strict mode limits images/connections/media to the app; trade-off: no direct browser access to external `http://` devices such as LAN printers.
- **Plugins « host » et clé de signature (S-04)** : un plugin à module `host` s'exécute dans le processus de Stellio avec les droits de l'application ; seule la signature Ed25519 (plus l'audit statique et le refus de rétrogradation) protège contre un code malveillant. Conservez la clé privée hors dépôt, hors sauvegarde en ligne et hors archive. **Révocation** : `STELLIO_PLUGIN_REVOKED_KEYS` (clés de 64 caractères ou empreintes de 16, séparées par des virgules) ou fichier `<données>/plugins/revoked_keys.json` (liste) ; une clé révoquée n'est plus jamais de confiance, même intégrée à Stellio ; si toutes les clés sont révoquées, aucun plugin signé n'est accepté (et la vérification ne se désactive pas). **Rotation** : voir `docs/SIGNING.md`. · Host plugins run in-process: key custody matters; revoked keys are never trusted again and revoking every key rejects all signed plugins.
- **Pas encore fait / Not done yet** : retrait de `'unsafe-inline'` (nonces) et relecture des affectations `innerHTML` ; découpage de `main.py` et `script.js` (Q-01, chantier continu : aucune nouvelle grosse fonction dans `main.py`, voir `CONTRIBUTING.md`).

## Ajouts 1.4.8 / Added in 1.4.8 (suite à l'audit 1.4.6, constats de gravité faible)
- **Corps JSON invalide (D-01)** : un garde global (`_reject_invalid_json_body`) répond 400 à tout corps JSON qui n'est pas un objet (null, liste, texte, nombre, JSON tronqué) et à tout champ de tête de type impossible (chemin ou nom non textuel, identifiant liste ou objet) sur `/api/` (hors `/api/x/`, routes des plugins) · An invalid JSON body now gets a 400 instead of a 500. Les lectures `request.json` sans repli sont remplacées par `get_json(silent=True)`. Test : `tests/test_invalid_json_body.py`.
- **Création de compte (U-01)** : le champ de réponse à la question secrète est toujours visible et validé par un message.
- **Tests (T-01)** : liste `ALL` de `modules/__init__.py` complétée ; tests de miniatures et de STEP rendus indépendants de l'espace disque et de l'environnement.
- **Hors périmètre Stellio / Out of scope** : l'analyse XML des plugins du catalogue (P-01) se corrige dans leurs dépôts (svg-print 1.0.5).


## Ajouts 1.4.9 / Added in 1.4.9

- S-05 : plus aucun `eval` à l'enregistrement des routes (`modules/*.py`, plugins intégrés) ; les décorateurs sont résolus par nom dans l'espace du module hôte. / No more `eval` when registering routes.
- S-06 : test de base (`tests/test_v149_hardening.py`) qui échoue si un nouveau SQL construit en texte apparaît ; la corbeille valide le nom de table. / Baseline test fails on new text-built SQL; trash validates table names.
- S-07 : `/api/network-info` reste public (script de pré-connexion de la page) mais ne renvoie l'URL distante qu'une fois connecté. / Remote URL only returned when signed in.
- S-08 : détection HTTPS derrière proxy (Forwarded, X-Forwarded-Ssl) pour le cookie `Secure` ; `STELLIO_SESSION_DAYS` (1–90, 30 par défaut). / HTTPS detection behind proxies; configurable session length.
- P-03 : lecture des entrées d'archives 3MF/AMF plafonnée (256 Mo ; 1 Go pour G-code). Les plugins paint-stock et split-color n'ouvrent aucune archive en lecture (écriture seulement). / Archive entry reads capped.
