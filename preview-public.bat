@echo off
cd /d "%~dp0"
if not exist "docs\index.html" (
  echo Run build-site.bat first.
  pause
  exit /b 1
)
start "" "%~dp0docs\index.html"
