@echo off
cd /d "%~dp0"
py -3 publish-site.py --check
if errorlevel 1 (
  pause
  exit /b 1
)
pause
