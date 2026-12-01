# Kinetická energia – Ek = ½ · m · v²

Aplikácia v Pythone (Tkinter + matplotlib).

## Čo aplikácia robí
1. Vygeneruje pole **50 náhodných rýchlostí** v (1–30 m/s).
2. Práca s poľom: **zoradenie**, **minimum**, **maximum**, **priemer**.
3. Výpočet kinetickej energie **Ek = ½ · m · v²** pre každú hodnotu.
4. **Jeden graf**: modrá čiara = pôvodné hodnoty (v), červená čiara = vypočítané hodnoty (Ek).
   Vedľa grafu sú min/max hodnoty rýchlosti aj energie.
5. GUI: vstupné polia (hmotnosť, rýchlosť), tlačidlá, popisy (label) –
   výpočet Ek pre ľubovoľné číslo.

## Spustenie
```
pip install -r requirements.txt
python main.py
```

## Vytvorenie .exe
Spustite `build_exe.bat` (alebo ručne):
```
pyinstaller --onefile --windowed --name KinetickaEnergia main.py
```
Výsledok: `dist/KinetickaEnergia.exe` – beží aj bez nainštalovaného Pythonu.

## Súbory
- `main.py` – GUI (Tkinter)
- `graf.py` – vykreslenie grafu
- `vypocty.py` – generovanie hodnôt, práca s poľom, vzorec
