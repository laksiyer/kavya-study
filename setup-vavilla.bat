@echo off
cd /d "%~dp0"
python vikramarka\vavilla\install.py
if errorlevel 1 exit /b 1
call build-site.bat
