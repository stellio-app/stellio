@echo off
rem Publie la version courante sur GitHub sans erreur "fetch first".
rem Usage : publier.bat "V 1.3.1"
rem Le workflow "Build APK" commit apk/ sur main apres chaque release : on reprend l'APK distant,
rem on commit, on se met a jour par rebase, puis on pousse.
set MSG=%~1
if "%MSG%"=="" set MSG=Mise a jour
git fetch origin main || exit /b 1
git checkout origin/main -- apk
git add .
git commit -m "%MSG%"
git pull --rebase --autostash origin main || exit /b 1
git push origin main
