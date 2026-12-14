# Envoyer vers Stellio (extension navigateur)

Extension Manifest V3 minimale (Chrome, Edge, Firefox ≥ 115). **Safari n'est pas pris en charge.** Un clic sur l'icône envoie l'adresse de l'onglet actif (Printables, MakerWorld, Thingiverse…)
dans la **boîte de réception** de votre Stellio. Elle ne télécharge rien : la fenêtre **Télécharger** de Stellio affiche les liens reçus, vous cliquez « Utiliser ».

## Installation
- **Depuis les boutiques** : [Chrome](https://chromewebstore.google.com/detail/envoyer-vers-stellio/pccnmjpmlheokckanhmpkmdlangcfnfl) · [Edge](https://microsoftedge.microsoft.com/addons/detail/cngnabepmcgamldiccmakoflidiigncm) · [Firefox](https://addons.mozilla.org/fr/firefox/addon/stellio-app/).

### Hors boutique (développement)
- **Automatique (1.3.2)** : dans Stellio, fenêtre Télécharger › « Installer l'extension navigateur ». Le bouton crée le jeton, prépare un dossier déjà réglé et ouvre la page des extensions ; il reste le clic « Charger l'extension non empaquetée » ; sous Firefox l'icône est placée directement dans la barre, sous Chrome/Edge il faut l'épingler (menu puzzle : aucun navigateur ne permet de le faire à votre place) (les navigateurs interdisent l'installation silencieuse hors boutique).
- Chrome / Edge : `chrome://extensions` → mode développeur → « Charger l'extension non empaquetée » → dossier `browser-extension/`.
- Firefox : `about:debugging` → « Ce Firefox » → « Charger un module complémentaire temporaire » → `manifest.json`.

## Réglages
Dans Stellio : Réglages › Jetons d'accès → créez un jeton avec le droit **écriture**. Dans l'extension, ouvrez « Réglages », saisissez l'adresse de Stellio et le jeton.
Le jeton reste dans le stockage local du navigateur et n'est envoyé qu'à cette adresse.

## Limites
Non essayée sur les sites réels (pas d'accès depuis l'environnement de développement) ; pas d'icône ni de publication sur les boutiques ; l'adresse de la page est envoyée telle quelle.
