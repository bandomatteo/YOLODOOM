@echo off

:: Check for administrator privileges
net session >nul 2>&1
if %errorlevel% neq 0 (
    powershell Start-Process "%~f0" -Verb RunAs
    exit
)

:: Move to script directory
cd /d "%~dp0"
echo Rember to start DOOM before this script!
echo ======================================
echo Starting YOLODOOM as Administrator...
echo ======================================

yolodoom\Scripts\python.exe main.py

echo.
echo ===== Program finished =====
pause
