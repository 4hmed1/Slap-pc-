@echo off
chcp 65001 > nul
echo.
echo Building SlapPC Windows executable...
echo.

:: Check Python
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found. Install Python 3.8+ first.
    pause
    exit /b 1
)

:: Install build deps
pip install -r requirements.txt --quiet
pip install pyinstaller --quiet

:: Build
pyinstaller --noconfirm --onefile --windowed --name SlapPC --icon=assets\icon.png --add-data "app\sounds;sounds" app\slappc.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Build failed.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo   Build complete!
echo   Check dist\SlapPC.exe
echo ==========================================
echo.
pause
