@echo off
cd /d "%~dp0"
setlocal
set FAIL=0
where py >nul 2>nul
if errorlevel 1 (
 echo Python launcher py not found. Install Python 3 or run the scripts with python.
 goto failed
)
py -3 import-mallinatha.py
if errorlevel 1 set FAIL=1
py -3 import-kale.py
if errorlevel 1 set FAIL=1
py -3 import-himalaya-images.py
if errorlevel 1 set FAIL=1
py -3 build-site.py
if errorlevel 1 goto failed
if "%FAIL%"=="1" (
 echo Some imports failed. Existing data preserved where possible. Review before publishing.
) else (
 echo Imports returned success. Review source text, OCR and images before publishing.
)
start "" "%~dp0docs\index.html"
pause
exit /b %FAIL%
:failed
echo Build failed. Do not publish.
pause
exit /b 1
