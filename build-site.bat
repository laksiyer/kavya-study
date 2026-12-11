@echo off
cd /d "%~dp0"
py -3 build-site.py
if errorlevel 1 (
  pause
  exit /b 1
)
start "" "%~dp0docs\index.html"
pause
