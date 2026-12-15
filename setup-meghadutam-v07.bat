@echo off
cd /d "%~dp0"
py -3 meghadutam\install-v07.py
if errorlevel 1 goto fail
py -3 build-site.py
if errorlevel 1 goto fail
start "" "%~dp0docs\meghadutam\index.html"
pause
exit /b 0
:fail
pause
exit /b 1
