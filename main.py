"""
Aplikácia: Kinetická energia  Ek = 1/2 * m * v^2
GUI v Tkinter + graf v matplotlib.
"""
import tkinter as tk
from tkinter import ttk, messagebox

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from vypocty import (HMOTNOST_PREDVOLENA, generuj_rychlosti, zorad, statistika,
                     kineticka_energia, vypocitaj_energie, na_cislo)
from graf import vykresli_graf, MODRA, CERVENA


class Aplikacia:
    def __init__(self, root):
        self.root = root
        root.title("Kinetická energia - Ek = ½ · m · v²")
        root.geometry("1150x700")
        root.minsize(1000, 620)

        self.rychlosti = generuj_rychlosti()


        self.var_m = tk.StringVar(value=str(HMOTNOST_PREDVOLENA))
        self.var_zoradit = tk.BooleanVar(value=True)
        self.var_v = tk.StringVar()
        self.var_vysledok = tk.StringVar(value="Výsledok: -")
        kluce = ("m", "v_min", "v_max", "v_priemer", "e_min", "e_max", "e_priemer")
        self.stat = {k: tk.StringVar(value="-") for k in kluce}

        self._vytvor_gui()
        self.prekresli()


    def _vytvor_gui(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)


        horny = ttk.Frame(self.root, padding=10)
        horny.grid(row=0, column=0, columnspan=2, sticky="ew")

        ttk.Label(horny, text="Hmotnosť m [kg]:").pack(side="left")
        zadanie_m = ttk.Entry(horny, textvariable=self.var_m, width=10)
        zadanie_m.pack(side="left", padx=(5, 15))
        zadanie_m.bind("<Return>", lambda e: self.prekresli())

        ttk.Button(horny, text="Generovať nové náhodné hodnoty",
                   command=self.generuj_nove).pack(side="left", padx=5)
        ttk.Button(horny, text="Prepočítať graf",
                   command=self.prekresli).pack(side="left", padx=5)
        ttk.Checkbutton(horny, text="Zoradiť od najmenšej po najväčšiu",
                        variable=self.var_zoradit,
                        command=self.prekresli).pack(side="left", padx=15)


        graf_ram = ttk.Frame(self.root)
        graf_ram.grid(row=1, column=0, sticky="nsew", padx=(10, 5))
        self.fig = Figure(figsize=(7, 4.5), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=graf_ram)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)


        panel = ttk.Frame(self.root, padding=(5, 0, 10, 0))
        panel.grid(row=1, column=1, sticky="n")
        panel.columnconfigure(1, minsize=140)

        tk.Label(panel, text="Pôvodné hodnoty (rýchlosť v)", fg=MODRA,
                 font=("Segoe UI", 10, "bold")).grid(row=0, column=0, columnspan=2,
                                                      sticky="w", pady=(10, 4))
        self._riadok(panel, 1, "Hmotnosť m:", "m", "kg")
        self._riadok(panel, 2, "Minimum v:", "v_min", "m/s")
        self._riadok(panel, 3, "Maximum v:", "v_max", "m/s")
        self._riadok(panel, 4, "Priemer v:", "v_priemer", "m/s")

        tk.Label(panel, text="Vypočítané hodnoty (energia Ek)", fg=CERVENA,
                 font=("Segoe UI", 10, "bold")).grid(row=5, column=0, columnspan=2,
                                                      sticky="w", pady=(20, 4))
        self._riadok(panel, 6, "Minimum Ek:", "e_min", "J")
        self._riadok(panel, 7, "Maximum Ek:", "e_max", "J")
        self._riadok(panel, 8, "Priemer Ek:", "e_priemer", "J")


        dolny = ttk.LabelFrame(self.root, text="Výpočet Ek pre ľubovoľnú rýchlosť",
                               padding=10)
        dolny.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=10)

        ttk.Label(dolny, text="Rýchlosť v [m/s]:").pack(side="left")
        zadanie_v = ttk.Entry(dolny, textvariable=self.var_v, width=12)
        zadanie_v.pack(side="left", padx=(5, 10))
        zadanie_v.bind("<Return>", lambda e: self.vypocitaj_jedno())
        ttk.Button(dolny, text="Vypočítať Ek",
                   command=self.vypocitaj_jedno).pack(side="left")
        ttk.Label(dolny, textvariable=self.var_vysledok, width=60,
                  anchor="w").pack(side="left", padx=15)

    def _riadok(self, rodic, riadok, text, kluc, jednotka):
        ttk.Label(rodic, text=text, width=13, anchor="w").grid(
            row=riadok, column=0, sticky="w", pady=2)
        ttk.Label(rodic, textvariable=self.stat[kluc], width=16, anchor="e").grid(
            row=riadok, column=1, sticky="e", pady=2)
        ttk.Label(rodic, text=jednotka, width=4, anchor="w").grid(
            row=riadok, column=2, sticky="w", padx=(4, 0))


    def _nacitaj_hmotnost(self):
        try:
            m = na_cislo(self.var_m.get())
            if m <= 0:
                raise ValueError
            return m
        except ValueError:
            messagebox.showerror("Chyba", "Hmotnosť musí byť kladné číslo (napr. 2 alebo 2,5).")
            return None

    def generuj_nove(self):
        self.rychlosti = generuj_rychlosti()
        self.prekresli()

    def prekresli(self):
        m = self._nacitaj_hmotnost()
        if m is None:
            return
        v = zorad(self.rychlosti) if self.var_zoradit.get() else list(self.rychlosti)
        ek = vypocitaj_energie(v, m)

        vykresli_graf(self.fig, v, ek)
        self.canvas.draw()

        sv, se = statistika(v), statistika(ek)
        self.stat["m"].set(f"{m:g}")
        self.stat["v_min"].set(f"{sv['min']:.2f}")
        self.stat["v_max"].set(f"{sv['max']:.2f}")
        self.stat["v_priemer"].set(f"{sv['priemer']:.2f}")
        self.stat["e_min"].set(f"{se['min']:.2f}")
        self.stat["e_max"].set(f"{se['max']:.2f}")
        self.stat["e_priemer"].set(f"{se['priemer']:.2f}")

    def vypocitaj_jedno(self):
        m = self._nacitaj_hmotnost()
        if m is None:
            return
        try:
            v = na_cislo(self.var_v.get())
        except ValueError:
            messagebox.showerror("Chyba", "Rýchlosť musí byť číslo (napr. 12 alebo 12,5).")
            return
        ek = kineticka_energia(m, v)
        self.var_vysledok.set(f"Ek = ½ · {m:g} · {v:g}² = {ek:.2f} J")


def main():
    root = tk.Tk()
    Aplikacia(root)
    root.mainloop()


if __name__ == "__main__":
    main()
