#!/usr/bin/env bash
# Publie la version courante sur GitHub sans erreur « fetch first ».
# Usage : ./publier.sh "V 1.3.2"
# Pourquoi : après chaque release, le workflow « Build APK » commit apk/stellio.apk et
# apk/version.json sur main ([skip ci]). Votre dépôt local est alors en retard, et un
# simple « git push » est refusé. Ce script reprend l'APK distant (pour ne jamais
# l'écraser par une copie périmée), commit, se remet à jour avec un rebase, puis pousse.
set -e
MSG="${1:-Mise à jour}"
git fetch origin main
git checkout origin/main -- apk 2>/dev/null || true
git add .
git commit -m "$MSG" || echo "(rien de nouveau à valider)"
git pull --rebase --autostash origin main
git push origin main
