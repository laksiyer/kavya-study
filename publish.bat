@echo off
cd /d "%~dp0"
py -3 build-site.py
if errorlevel 1 (
  pause
  exit /b 1
)
start "" "%~dp0docs\index.html"
echo Review the public preview first. A normal push includes any unpushed main commits.
py -3 publish-site.py
if errorlevel 1 (
  pause
  exit /b 1
)
pause
