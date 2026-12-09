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
- **Démo publique** : lecture seule, aucun fichier récupérable · Read-only public demo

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
