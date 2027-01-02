@echo off
setlocal EnableDelayedExpansion

if not defined STELLIO_MANAGER_RELAUNCHED (
    set "STELLIO_MANAGER_RELAUNCHED=1"
    cmd /k "%~f0"
    exit /b
)

chcp 65001 >nul
rem Racine du projet = le dossier qui contient main.py (dossier du script, parent, grand-parent, ou un sous-dossier de ceux-ci)
set "ROOT="
for %%P in ("%~dp0." "%~dp0.." "%~dp0..\..") do (
    if not defined ROOT if exist "%%~fP\main.py" set "ROOT=%%~fP\"
)
if not defined ROOT (
    for %%P in ("%~dp0." "%~dp0.." "%~dp0..\..") do (
        for /d %%D in ("%%~fP\*") do (
            if not defined ROOT if exist "%%D\main.py" set "ROOT=%%D\"
        )
    )
)
if not defined ROOT (
    cd /d "%~dp0.."
    for %%I in ("%CD%") do set "ROOT=%%~fI\"
)
cd /d "!ROOT!"


cls
echo ╔═══════════════════╗
echo ║  STELLIO MANAGER  ║
echo ╚═══════════════════╝
echo.

set "SRC_DIR=."
set "OUT_NAME=Stellio"

set "VERSION="

if exist "!SRC_DIR!\main.py" (
    for /f "tokens=2 delims==" %%a in ('findstr /B /C:"CURRENT_VERSION = " "!SRC_DIR!\main.py"') do (
        if not defined VERSION (
            set "VERSION=%%a"
            set "VERSION=!VERSION:"=!"
            set "VERSION=!VERSION: =!"
        )
    )
)
:VERSION_FOUND
if "!VERSION!"=="" (
    echo [!] Impossible de lire CURRENT_VERSION dans !SRC_DIR!\main.py.
    set "VERSION=0.0.0"
)

:ACTION_MENU
cls
echo ============================================
echo  !OUT_NAME!  —  version detectee : !VERSION!
echo ============================================
echo  [1] Lancer en mode test 
echo  [2] Lancer en mode test (DEBUG - logs detailles)
echo  [3] Lancer le dossier "test" (nouvelles fonctionnalites)
echo  [4] Verifier / installer les dependances
echo  [5] Nettoyer le dossier "test" (retire les fichiers obsoletes)
echo  [6] Publier la release : commit + push sur stellio-app/stellio + signature
echo  [7] Signer une release deja construite (sans nouveau push)
echo  [8] Plugins : signer tous les plugins (nouveaux plugins)
echo  [9] Plugins : signer + publier sur GitHub (releases, catalogue)
echo  [10] Quitter
echo.
set /p "ACTION=Votre choix (1 a 10) : "
set "ACTION=%ACTION: =%"

if "%ACTION%"=="1" (
    call :DO_LAUNCH_TEST
    goto :ACTION_MENU
)
if "%ACTION%"=="2" (
    call :DO_LAUNCH_TEST_DEBUG
    goto :ACTION_MENU
)
if "%ACTION%"=="3" (
    call :DO_LAUNCH_TEST_FOLDER
    goto :ACTION_MENU
)
if "%ACTION%"=="4" (
    call :CHECK_VENV
    call :INSTALL_AND_CHECK_DEPS
    pause
    goto :ACTION_MENU
)
if "%ACTION%"=="5" (
    call :DO_CLEAN_TEST
    goto :ACTION_MENU
)
if "%ACTION%"=="6" (
    call :DO_PUBLISH full
    goto :ACTION_MENU
)
if "%ACTION%"=="7" (
    call :DO_PUBLISH sign
    goto :ACTION_MENU
)
if "%ACTION%"=="8" (
    call :DO_PLUGINS sign
    goto :ACTION_MENU
)
if "%ACTION%"=="9" (
    call :DO_PLUGINS publish
    goto :ACTION_MENU
)
if "%ACTION%"=="10" (
    echo.
    echo ============================================
    echo A bientot !
    echo ============================================
    pause
    exit /b
)

echo Choix invalide.
pause
goto :ACTION_MENU

:CHECK_VENV
if exist "venv\Scripts\python.exe" exit /b 0

echo.
echo ============================================
echo [*] venv introuvable — creation en cours...
echo ============================================
if exist "python\python.exe" (
    "python\python.exe" -m venv "venv"
    if exist "venv\Scripts\python.exe" (
        echo [OK] venv cree avec python\python.exe embarque.
        exit /b 0
    )
)

echo.
echo ============================================
echo [X] ERREUR : impossible de creer venv\Scripts\python.exe.
echo Cree-le manuellement avec :  python -m venv venv
echo ============================================
pause
exit /b 1

:INSTALL_AND_CHECK_DEPS
echo.
echo ============================================
echo Mise a jour de pip et installation des dependances
echo (venv\Scripts\python.exe -m pip install -r requirements.txt)
echo ============================================
if not exist "requirements.txt" (
    echo.
    echo [X] ERREUR : requirements.txt introuvable a la racine du projet.
    pause
    exit /b 1
)

venv\Scripts\python.exe -m pip install --upgrade pip >nul
venv\Scripts\python.exe -m pip install --upgrade -r requirements.txt
if errorlevel 1 (
    echo.
    echo [X] ERREUR : l'installation d'une ou plusieurs dependances a echoue.
    echo Regarde le message pip ci-dessus pour savoir laquelle.
    pause
    exit /b 1
)

echo.
echo ============================================
echo Verification EN PROFONDEUR des dependances (import reel + attribut
echo attendu, pas juste "le module s'importe") + correction automatique
echo si un module est manquant ou remplace par le mauvais paquet
echo (ex : "websocket" installe a la place de "websocket-client").
echo ============================================
if not exist "check_deps.py" (
    echo.
    echo [X] ERREUR : check_deps.py introuvable a la racine du projet.
    echo Ce fichier est la source de verite partagee avec main.py — sans
    echo lui la verification des dependances retombe sur un simple "import"
    echo qui ne detecte pas les collisions de paquets type websocket.
    pause
    exit /b 1
)

venv\Scripts\python.exe check_deps.py --fix
if errorlevel 1 (
    echo.
    echo ============================================
    echo [X] Au moins une dependance manque ou ne fonctionne pas correctement,
    echo     meme apres tentative de correction automatique.
    echo La compilation risque de produire un EXE casse.
    echo ============================================
    pause
    exit /b 1
)

echo.
echo ============================================
echo Toutes les dependances sont installees et fonctionnelles.
echo ============================================
exit /b 0

:DO_PUBLISH
setlocal EnableDelayedExpansion
set "PUB_MODE=%~1"
set "REPO=stellio-app/stellio"
echo.
echo ============================================
if "!PUB_MODE!"=="sign" (echo  SIGNATURE DE LA RELEASE) else (echo  PUBLICATION + SIGNATURE DE LA RELEASE)
echo  Depot : !REPO!
echo ============================================

if not defined STELLIO_KEY set "STELLIO_KEY=%USERPROFILE%\stellio_plugins.key"
if not exist "!STELLIO_KEY!" if exist "!ROOT!..\nouveaux plugins\stellio_plugins.key" set "STELLIO_KEY=!ROOT!..\nouveaux plugins\stellio_plugins.key"
if not exist "!STELLIO_KEY!" if exist "!ROOT!..\stellio_plugins.key" set "STELLIO_KEY=!ROOT!..\stellio_plugins.key"
if not exist "!STELLIO_KEY!" (
    echo [X] Cle de signature introuvable : !STELLIO_KEY!
    echo     Definissez STELLIO_KEY=chemin\vers\stellio_plugins.key puis relancez.
    echo     La cle privee ne doit JAMAIS etre dans le depot.
    goto :PUB_FAIL
)
where gh >nul 2>nul || (echo [X] GitHub CLI introuvable : installez-le puis lancez "gh auth login". & goto :PUB_FAIL)
where git >nul 2>nul || (echo [X] git introuvable. & goto :PUB_FAIL)
set "PY=python"
where python >nul 2>nul || set "PY=py -3"
!PY! -c "import cryptography" >nul 2>nul || (echo [X] Installez le paquet Python : pip install cryptography & goto :PUB_FAIL)
if not exist "!ROOT!tools\plugin_sign.py" (echo [X] tools\plugin_sign.py introuvable. & goto :PUB_FAIL)

set "TAG=v!VERSION!"
echo.
echo Version : !VERSION!   Tag : !TAG!
set "PUB_MSG="
if "!PUB_MODE!"=="full" (
    set /p "PUB_MSG=Message de commit (Entree = V !VERSION!) : "
    if "!PUB_MSG!"=="" set "PUB_MSG=V !VERSION!"
)
set "PUB_OK="
set /p "PUB_OK=Continuer ? (o/N) : "
if /i not "!PUB_OK!"=="o" (echo Annule. & goto :PUB_END)

if "!PUB_MODE!"=="sign" goto :PUB_SIGN
git ls-remote --tags origin !TAG! | findstr /c:"!TAG!" >nul && (
    echo Le tag !TAG! existe deja : pas de nouveau build, on passe a la signature.
    goto :PUB_SIGN
)

git fetch origin main || goto :PUB_FAIL
git checkout origin/main -- apk
git add .
git commit -m "!PUB_MSG!"
git pull --rebase --autostash origin main || goto :PUB_FAIL
git push origin main || goto :PUB_FAIL

echo.
echo Attente du demarrage du workflow de release...
timeout /t 25 /nobreak >nul
set "RUNID="
for /f %%i in ('gh run list --repo !REPO! --workflow build-and-sign.yml --branch main --limit 1 --json databaseId --jq ".[0].databaseId"') do set "RUNID=%%i"
if not defined RUNID (echo [X] Workflow introuvable : lancez-le a la main sur GitHub puis utilisez l'option 7. & goto :PUB_FAIL)
echo Workflow !RUNID! en cours (20 a 40 minutes environ)...
gh run watch !RUNID! --repo !REPO! --exit-status || (echo [X] Le build a echoue : rien n'est signe. & goto :PUB_FAIL)

:PUB_SIGN
set "WORK=%TEMP%\stellio-signature-!VERSION!"
if exist "!WORK!" rmdir /s /q "!WORK!"
mkdir "!WORK!" || goto :PUB_FAIL
echo.
echo Telechargement des fichiers de la release !TAG!...
gh release download !TAG! --repo !REPO! --dir "!WORK!" --clobber || (echo [X] Release !TAG! introuvable ou incomplete. & goto :PUB_FAIL)

set "COUNT=0"
for %%f in ("!WORK!\*") do (
    set "EXT=%%~xf"
    set "SKIP=1"
    if /i "!EXT!"==".zip" set "SKIP=0"
    if /i "!EXT!"==".exe" set "SKIP=0"
    if /i "!EXT!"==".msi" set "SKIP=0"
    if /i "!EXT!"==".dmg" set "SKIP=0"
    if /i "!EXT!"==".appimage" set "SKIP=0"
    if /i "!EXT!"==".gz" set "SKIP=0"
    if "!SKIP!"=="0" (
        echo Signature de %%~nxf
        !PY! "!ROOT!tools\plugin_sign.py" update "!STELLIO_KEY!" "%%f" !VERSION! || goto :PUB_FAIL
        set /a COUNT+=1
    )
)
if "!COUNT!"=="0" (echo [X] Aucun fichier a signer dans la release. & goto :PUB_FAIL)

git fetch origin tag !TAG! --force >nul 2>nul
set "COMMIT="
for /f %%c in ('git rev-list -n 1 !TAG!') do set "COMMIT=%%c"
if defined COMMIT (
    pushd "!WORK!"
    !PY! "!ROOT!tools\plugin_sign.py" gitupdate "!STELLIO_KEY!" !TAG! !COMMIT! !VERSION!
    set "GITSIG=!ERRORLEVEL!"
    popd
    if not "!GITSIG!"=="0" (echo [X] Echec de signature du tag. & goto :PUB_FAIL)
) else (
    echo [!] Tag !TAG! introuvable en local : signature git ignoree.
)

echo.
echo Envoi des signatures sur la release...
gh release upload !TAG! "!WORK!\*.sig" --repo !REPO! --clobber || (echo [X] Envoi des signatures echoue. & goto :PUB_FAIL)
echo.
echo [OK] !COUNT! fichier(s) signe(s) pour !TAG!.
echo      Dossier temporaire : !WORK!
goto :PUB_END

:PUB_FAIL
echo.
echo [X] Operation interrompue.

:PUB_END
echo.
pause
endlocal
exit /b 0

:DO_PLUGINS
setlocal EnableDelayedExpansion
set "PL_MODE=%~1"
set "PL_DIR="
if defined STELLIO_PLUGINS_DIR if exist "!STELLIO_PLUGINS_DIR!\outils\signer-tous-les-plugins.bat" set "PL_DIR=!STELLIO_PLUGINS_DIR!"
if not defined PL_DIR (
    for %%P in ("!ROOT!..\nouveaux plugins" "!ROOT!..\stellio-plugins" "!ROOT!nouveaux plugins") do (
        if not defined PL_DIR if exist "%%~fP\outils\signer-tous-les-plugins.bat" set "PL_DIR=%%~fP"
    )
)
if not defined PL_DIR (
    echo.
    echo [!] outils\signer-tous-les-plugins.bat introuvable a cote du projet.
    echo     Astuce : definissez STELLIO_PLUGINS_DIR pour ne plus avoir a le saisir.
    set /p "PL_DIR=Dossier des plugins, celui qui contient outils\signer-tous-les-plugins.bat : "
    if defined PL_DIR set "PL_DIR=!PL_DIR:"=!"
)
if not defined PL_DIR (echo Annule. & goto :PL_END)
if not exist "!PL_DIR!\outils\signer-tous-les-plugins.bat" (
    echo [X] outils\signer-tous-les-plugins.bat introuvable dans : !PL_DIR!
    goto :PL_END
)
if not exist "!PL_DIR!\plugins" (
    echo [X] Dossier "plugins" introuvable dans : !PL_DIR!
    goto :PL_END
)
echo.
echo ============================================
if "!PL_MODE!"=="publish" (echo  PLUGINS : SIGNATURE + PUBLICATION) else (echo  PLUGINS : SIGNATURE)
echo  Dossier : !PL_DIR!
echo  Depot   : stellio-app/stellio-plugins
echo ============================================
echo  Rappel : publiez d'abord le coeur Stellio (option 6) si les plugins
echo  necessitent la nouvelle version.
echo  Rappel : la cle stellio_plugins.key ne doit jamais etre dans un depot.
echo.
set "PL_OK="
set /p "PL_OK=Continuer ? (o/N) : "
if /i not "!PL_OK!"=="o" (echo Annule. & goto :PL_END)
pushd "!PL_DIR!"
if "!PL_MODE!"=="publish" (
    call "!PL_DIR!\outils\signer-tous-les-plugins.bat" /publier
) else (
    call "!PL_DIR!\outils\signer-tous-les-plugins.bat"
)
popd
:PL_END
echo.
pause
endlocal
exit /b 0

:DO_CLEAN_TEST
setlocal
set "TEST_DIR=%ROOT%test"
set "CLEAN_PY="
for %%P in ("%~dp0nettoyer_test.py" "%ROOT%nettoyer_test.py" "%ROOT%tools\nettoyer_test.py") do (
    if not defined CLEAN_PY if exist "%%~P" set "CLEAN_PY=%%~P"
)

echo.
echo ============================================
echo  NETTOYAGE DU DOSSIER "test"
echo ============================================

if not exist "!TEST_DIR!\main.py" (
    echo [X] ERREUR : dossier "test" introuvable ou sans main.py.
    echo Chemin attendu : !TEST_DIR!
    pause
    endlocal & exit /b 1
)
if not defined CLEAN_PY (
    echo [X] ERREUR : nettoyer_test.py introuvable.
    echo Place-le a cote de stellio_manager.bat ou a la racine du projet.
    pause
    endlocal & exit /b 1
)

set "CLEAN_EXE="
if exist "%ROOT%venv\Scripts\python.exe" set "CLEAN_EXE=%ROOT%venv\Scripts\python.exe"
if not defined CLEAN_EXE if exist "%ROOT%python\python.exe" set "CLEAN_EXE=%ROOT%python\python.exe"
if not defined CLEAN_EXE set "CLEAN_EXE=python"

echo [*] Dossier analyse : !TEST_DIR!
echo.
"!CLEAN_EXE!" -I "!CLEAN_PY!" "!TEST_DIR!" "%ROOT%test_nettoyage"
echo.
pause
endlocal
exit /b 0

:DO_LAUNCH_TEST_FOLDER
setlocal
set "TEST_DIR=%ROOT%test"

if not exist "!TEST_DIR!" (
    echo.
    echo ============================================
    echo [X] ERREUR : dossier "test" introuvable a la racine du projet.
    echo Chemin attendu : !TEST_DIR!
    echo ============================================
    pause
    endlocal & exit /b 1
)

set "TEST_MISSING="
for %%F in (main.py modules\__init__.py interface\index.html interface\script.js interface\style.css) do (
    if not exist "!TEST_DIR!\%%F" set "TEST_MISSING=!TEST_MISSING! %%F"
)
if not exist "!TEST_DIR!\assets" set "TEST_MISSING=!TEST_MISSING! assets\"

if defined TEST_MISSING (
    echo.
    echo ============================================
    echo [X] ERREUR : fichier(s^)/dossier(s^) manquant(s^) dans !TEST_DIR! :
    echo !TEST_MISSING!
    echo ============================================
    pause
    endlocal & exit /b 1
)

set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

call :CHECK_VENV
if errorlevel 1 (endlocal & exit /b 1)
call :INSTALL_AND_CHECK_DEPS
if errorlevel 1 (endlocal & exit /b 1)

set "STELLIO_DATA_DIR=%ROOT%stellio-data-test"
if not exist "!STELLIO_DATA_DIR!" mkdir "!STELLIO_DATA_DIR!"
if not exist "!STELLIO_DATA_DIR!\uploads" mkdir "!STELLIO_DATA_DIR!\uploads"

cls
echo ================================
echo   STELLIO  (dossier test^)
echo ================================
echo.
echo [*] Lancement depuis : !TEST_DIR!
echo [*] Donnees isolees dans : !STELLIO_DATA_DIR!
echo.

pushd "!TEST_DIR!"
"%ROOT%venv\Scripts\python.exe" main.py
popd

echo.
echo [INFO] L'application s'est arretee.
pause
endlocal
exit /b 0

:DO_LAUNCH_TEST_DEBUG
set "REAL_DATA_DIR=%STELLIO_DATA_DIR%"
if not defined REAL_DATA_DIR set "REAL_DATA_DIR=%APPDATA%\Stellio"
if not exist "!REAL_DATA_DIR!" mkdir "!REAL_DATA_DIR!" 2>nul
echo. > "!REAL_DATA_DIR!\.debug_session_pending"
echo.
echo ============================================
echo [DEBUG] Mode debug active pour ce lancement de test.
echo Logs au maximum (niveau DEBUG), fichier stellio.log dans :
echo !REAL_DATA_DIR!
echo ============================================
call :DO_LAUNCH_TEST DEBUG
exit /b 0

:DO_LAUNCH_TEST
set "TEST_MODE_SUFFIX="
if /i "%~1"=="DEBUG" set "TEST_MODE_SUFFIX= (DEBUG)"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

call :CHECK_VENV
if errorlevel 1 exit /b 1
call :INSTALL_AND_CHECK_DEPS
if errorlevel 1 exit /b 1

set "DATA_DIR=%ROOT%stellio-data"
if not exist "!DATA_DIR!" mkdir "!DATA_DIR!"
if not exist "!DATA_DIR!\uploads" mkdir "!DATA_DIR!\uploads"

if not exist "!SRC_DIR!\main.py" (
    echo.
    echo [X] ERREUR : !SRC_DIR!\main.py introuvable.
    pause
    exit /b 1
)

cls
echo ╔═══════════════╗
echo ║    STELLIO    ║
echo ╚═══════════════╝
echo.
echo [*] Lancement en mode test!TEST_MODE_SUFFIX! : !OUT_NAME!...
echo.

pushd "!SRC_DIR!"
"%ROOT%venv\Scripts\python.exe" main.py
popd

echo.
echo [INFO] L'application s'est arretee.
pause
exit /b 0

echo.
echo ============================================
echo Fin inattendue du script — voir les messages ci-dessus.
echo ============================================
pause
exit /b 1