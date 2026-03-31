@echo off
chcp 65001 > nul
echo.
echo   _____ _            ____   ____
echo  / ____^| ^|          ^|  _ \ / ___^|
echo ^| (___ ^| ^| __ _ _ __^| ^|_) ^| ^|
echo  \___ \^| ^|/ _` ^| '__\  __/^| ^|
echo  ____) ^| ^| (_^| ^| ^|_) ^| ^|   ^| ^|___
echo ^|_____/^|_^\__,_^| .__/^|_^|    \____^|
echo                ^| ^|  v1.0.0
echo                ^|_^|  by MAX Digital Studio
echo.
echo Installing SlapPC for Windows...
echo.

python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo Python not found! Please install Python 3.10+ from python.org
    echo Make sure to check "Add Python to PATH" during install
    pause
    exit /b 1
)

echo Installing dependencies...
pip install -r requirements.txt --quiet

if %errorlevel% neq 0 (
    echo.
    echo If you get errors, try running as Administrator.
    echo Or install with: pip install --user -r requirements.txt
    pause
    exit /b 1
)

echo.
echo [OK] All dependencies installed!
echo.
echo Starting SlapPC...
start "" pythonw app\slappc.py
echo.
echo SlapPC is now running in your system tray!
echo Look for the red hand icon in the bottom-right corner.
echo.
pause
