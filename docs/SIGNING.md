# Signing Stellio releases and plugins / Signature des versions et des plugins (1.2.9)

> No private key or certificate is shipped with the repository: everything below is **optional** and does nothing until you add your own secrets.
> Aucune clé ni aucun certificat n'est fourni avec le dépôt : tout ce qui suit est **facultatif** et ne fait rien tant que vous n'ajoutez pas vos propres secrets.

## 1. Executables / Exécutables

| Platform | Mechanism | Secrets (GitHub › Settings › Secrets) | Without secrets |
|---|---|---|---|
| Windows (`Stellio.exe`, installer) | Authenticode via `tools/sign_windows.ps1` (signtool, SHA-256, timestamp) | `WINDOWS_CERTIFICATE` (.pfx in base64), `WINDOWS_CERTIFICATE_PWD` | left unsigned (SmartScreen warning) |
| macOS (`Stellio.app`) | Developer ID + hardened runtime (already in `build-and-sign.yml`) | `MACOS_CERTIFICATE`, `MACOS_CERTIFICATE_PWD`, `MACOS_SIGNING_IDENTITY` | ad-hoc signature |
| Linux (AppImage) | not signed by the workflow; integrity through `SHA256SUMS.txt` | – | – |

Every release now also ships `SHA256SUMS.txt` (SHA-256 of every file except the `.sha256` files). Check with `sha256sum -c SHA256SUMS.txt`.
Encode a certificate: `base64 -w0 certificate.pfx` (Linux) or `[Convert]::ToBase64String([IO.File]::ReadAllBytes('certificate.pfx'))` (PowerShell).
Note: the Windows artifact keeps the historical name `stellio-installer-unsigned` even when the installer was signed.

## 2. Plugin archives / Archives de plugins (Ed25519)

1. On your own computer: `python tools/plugin_sign.py keygen stellio_plugins.key` — keep the private key offline; publish the **public** key (`OFFICIAL_PUBLIC_KEYS` in `modules/plugin_security.py`, or `STELLIO_PLUGIN_PUBKEYS` on the user's side).
2. By hand: `python tools/plugin_sign.py plugin stellio_plugins.key mon-plugin-1.0.0.zip` (or `signer-plugin.bat` on Windows), or for a whole folder `python tools/plugin_sign.py batch stellio_plugins.key dist` (writes `<archive>.sig.json`).
3. In CI (stellio-plugins repository): copy `.github/plugin-repo-templates/sign-plugins.yml`, add the secret `STELLIO_PLUGIN_KEY` (the 64 hexadecimal characters of the key file). Trade-off: a key stored as a CI secret is exposed to anyone who can modify the workflow; for the official catalogue prefer signing on your own computer.
4. Verify: `python tools/plugin_sign.py verify <public_key_hex> plugin.zip <signature_hex>`.

## 3. Plugin proposals / Propositions de plugins

`.github/plugin-repo-templates/validate-proposal.yml` (to copy into stellio-plugins) runs `tools/validate_plugin_proposal.py` on every issue labelled `plugin-proposal`: fields, id/repository format, the four commitments, then `plugin.json` / README / LICENSE of the proposed repository. It comments the result and sets `proposal-valid` / `needs-changes`. It never replaces the human code review.
