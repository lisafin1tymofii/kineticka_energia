@echo off
pip install -r requirements.txt
pyinstaller --onefile --windowed --name KinetickaEnergia main.py
echo.
echo Hotovo! Subor najdete v: dist\KinetickaEnergia.exe
pause
