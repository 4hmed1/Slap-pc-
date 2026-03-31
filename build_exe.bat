@echo off
echo Building SlapPC Windows executable...
pip install -r requirements.txt
pyinstaller --noconfirm --onefile --windowed --name SlapPC app\slappc.py
echo Build complete. Check dist\SlapPC.exe
pause
