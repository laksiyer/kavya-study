@echo off
cd /d "%~dp0"
py -3 kalividambanam\build.py
if errorlevel 1 goto fail
start "" "%~dp0private\kalividambanam\index.html"
exit /b 0
:fail
pause
exit /b 1
