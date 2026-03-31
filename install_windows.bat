@echo off
chcp 65001 > nul
setlocal enabledelayedexpansion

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
echo ==========================================
echo   SlapPC Installer for Windows
echo ==========================================
echo.

:: Check for Python
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Python not found on your system.
    echo.
    echo Trying to download Python installer...
    echo.
    
    :: Try to download Python
    where curl > nul 2>&1
    if %errorlevel% equ 0 (
        echo Downloading Python 3.11...
        curl -L -o "%TEMP%\python-installer.exe" "https://www.python.org/ftp/python/3.11.8/python-3.11.8-amd64.exe"
        if exist "%TEMP%\python-installer.exe" (
            echo Installing Python (this may take a minute)...
            "%TEMP%\python-installer.exe" /quiet InstallAllUsers=0 PrependPath=1 Include_test=0
            del "%TEMP%\python-installer.exe"
            
            :: Refresh PATH
            call refreshenv > nul 2>&1
            set "PATH=%LOCALAPPDATA%\Programs\Python\Python311;%LOCALAPPDATA%\Programs\Python\Python311\Scripts;%PATH%"
        ) else (
            echo [ERROR] Could not download Python.
            echo Please install Python 3.8+ from https://python.org
            echo Make sure to check "Add Python to PATH" during install.
            pause
            exit /b 1
        )
    ) else (
        echo [ERROR] Python not found and curl is not available.
        echo Please install Python 3.8+ from https://python.org
        echo Make sure to check "Add Python to PATH" during install.
        pause
        exit /b 1
    )
)

:: Verify Python again
python --version > nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python still not found after install attempt.
    echo Please open a new terminal and try again, or install manually.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYVER=%%i
echo [OK] Found %PYVER%
echo.

:: Install dependencies
echo Installing SlapPC dependencies...
echo This may take a minute on first run...
echo.

python -m pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet

if %errorlevel% neq 0 (
    echo.
    echo [!] Dependency install failed.
    echo Trying with --user flag...
    pip install --user -r requirements.txt --quiet
)

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Could not install dependencies.
    echo Try running this installer as Administrator.
    pause
    exit /b 1
)

echo.
echo [OK] All dependencies installed!
echo.

:: Create Start Menu shortcut
set "STARTMENU=%APPDATA%\Microsoft\Windows\Start Menu\Programs"
set "SHORTCUT=%STARTMENU%\SlapPC.lnk"

echo Creating Start Menu shortcut...
powershell -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut('%SHORTCUT%'); $s.TargetPath = 'pythonw'; $s.Arguments = '%~dp0app\slappc.py'; $s.WorkingDirectory = '%~dp0app'; $s.IconLocation = '%~dp0assets\icon.png'; $s.Description = 'Slap your PC. It screams back.'; $s.Save()" 2>nul

:: Ask about autostart
echo.
set /p AUTOSTART="Launch SlapPC automatically at startup? (Y/N): "
if /i "%AUTOSTART%"=="Y" (
    set "AUTOSTART_DIR=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
    powershell -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut('%AUTOSTART_DIR%\SlapPC.lnk'); $s.TargetPath = 'pythonw'; $s.Arguments = '%~dp0app\slappc.py'; $s.WorkingDirectory = '%~dp0app'; $s.Save()" 2>nul
    echo [OK] SlapPC will launch at startup.
)

:: Start the app
echo.
echo ==========================================
echo   Starting SlapPC...
echo ==========================================
echo.

start "" pythonw "%~dp0app\slappc.py"

echo.
echo SlapPC is now running in your system tray!
echo Look for the red hand icon in the bottom-right corner.
echo.
echo Right-click the tray icon to change settings.
echo.
pause
