@echo off
setlocal EnableDelayedExpansion
rem Publie la version courante sur stellio-app/stellio puis signe les fichiers de mise a jour de la release.
rem Usage : signer-et-publier.bat "V 1.5.2"            (message de commit facultatif)
rem Prerequis : git, GitHub CLI (gh, deja connecte avec "gh auth login"), Python avec le paquet cryptography.
rem Cle privee : variable STELLIO_KEY, sinon %USERPROFILE%\stellio_plugins.key (ne JAMAIS la mettre dans le depot).
rem Etapes : 1) commit + push sur main  2) attend la fin du workflow "Build, sign and release Stellio"
rem          3) telecharge les fichiers de la release, ecrit un .sig pour chacun  4) envoie les .sig sur la release
rem          5) signe aussi le tag pour les installations git (git-vX.Y.Z.sig)

set REPO=stellio-app/stellio
set MSG=%~1
if "%MSG%"=="" set MSG=Mise a jour

if "%STELLIO_KEY%"=="" set STELLIO_KEY=%USERPROFILE%\stellio_plugins.key
if not exist "%STELLIO_KEY%" (
  echo Cle de signature introuvable : %STELLIO_KEY%
  echo Definissez STELLIO_KEY=chemin\vers\stellio_plugins.key puis relancez.
  exit /b 1
)

where gh >nul 2>nul || (echo GitHub CLI introuvable : installez-le puis lancez "gh auth login". & exit /b 1)
where git >nul 2>nul || (echo git introuvable. & exit /b 1)
set PY=python
where python >nul 2>nul || set PY=py -3
%PY% -c "import cryptography" >nul 2>nul || (echo Installez le paquet Python : pip install cryptography & exit /b 1)

set VER=
for /f "tokens=2 delims==" %%a in ('findstr /b /c:"CURRENT_VERSION" main.py') do set VER=%%a
set VER=%VER: =%
set VER=%VER:"=%
if "%VER%"=="" (echo Version introuvable dans main.py. & exit /b 1)
set TAG=v%VER%
echo.
echo Version : %VER%   Tag : %TAG%   Depot : %REPO%
echo Message : %MSG%
set /p OK=Publier et signer cette version ? (o/N) : 
if /i not "%OK%"=="o" (echo Annule. & exit /b 0)

git ls-remote --tags origin %TAG% | findstr /c:"%TAG%" >nul && (
  echo Le tag %TAG% existe deja : pas de nouveau build. On passe directement a la signature.
  goto :sign
)

git fetch origin main || exit /b 1
git checkout origin/main -- apk
git add .
git commit -m "%MSG%"
git pull --rebase --autostash origin main || exit /b 1
git push origin main || exit /b 1

echo.
echo Attente du demarrage du workflow de release...
timeout /t 25 /nobreak >nul
set RUNID=
for /f %%i in ('gh run list --repo %REPO% --workflow build-and-sign.yml --branch main --limit 1 --json databaseId --jq ".[0].databaseId"') do set RUNID=%%i
if "%RUNID%"=="" (echo Workflow introuvable : lancez-le a la main sur GitHub puis relancez ce fichier. & exit /b 1)
echo Workflow %RUNID% en cours (peut durer 20 a 40 minutes)...
gh run watch %RUNID% --repo %REPO% --exit-status || (echo Le build a echoue : rien n'est signe. & exit /b 1)

:sign
set WORK=%TEMP%\stellio-signature-%VER%
if exist "%WORK%" rmdir /s /q "%WORK%"
mkdir "%WORK%" || exit /b 1
echo.
echo Telechargement des fichiers de la release %TAG%...
gh release download %TAG% --repo %REPO% --dir "%WORK%" --clobber || (echo Release %TAG% introuvable. & exit /b 1)

set COUNT=0
for %%f in ("%WORK%\*") do (
  set EXT=%%~xf
  set SKIP=1
  if /i "!EXT!"==".zip" set SKIP=0
  if /i "!EXT!"==".exe" set SKIP=0
  if /i "!EXT!"==".msi" set SKIP=0
  if /i "!EXT!"==".dmg" set SKIP=0
  if /i "!EXT!"==".appimage" set SKIP=0
  if /i "!EXT!"==".gz" set SKIP=0
  if "!SKIP!"=="0" (
    echo Signature de %%~nxf
    %PY% tools\plugin_sign.py update "%STELLIO_KEY%" "%%f" %VER% || (echo Echec de signature. & exit /b 1)
    set /a COUNT+=1
  )
)
if %COUNT%==0 (echo Aucun fichier a signer dans la release. & exit /b 1)

git fetch origin tag %TAG% --force >nul 2>nul
set COMMIT=
for /f %%c in ('git rev-parse %TAG%^^{commit}') do set COMMIT=%%c
if not "%COMMIT%"=="" (
  pushd "%WORK%"
  %PY% "%~dp0tools\plugin_sign.py" gitupdate "%STELLIO_KEY%" %TAG% %COMMIT% %VER% || (popd & echo Echec de signature du tag. & exit /b 1)
  popd
) else (
  echo Tag %TAG% introuvable en local : signature git ignoree.
)

echo.
echo Envoi des signatures sur la release...
gh release upload %TAG% "%WORK%\*.sig" --repo %REPO% --clobber || (echo Envoi des signatures echoue. & exit /b 1)
echo.
echo Termine : %COUNT% fichier(s) signe(s) pour %TAG%. Dossier temporaire : %WORK%
endlocal
