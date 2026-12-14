@echo off
cd /d "%~dp0"
py -3 vikramarka\build.py
if errorlevel 1 goto fail
start "" "%~dp0private\vikramarka\index.html"
exit /b 0
:fail
pause
exit /b 1
