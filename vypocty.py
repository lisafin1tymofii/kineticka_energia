"""Logika aplikácie: generovanie hodnôt, práca s poľom a výpočet kinetickej energie."""
import math
import random

POCET_HODNOT = 50        # min. 50 náhodných hodnôt
V_MIN, V_MAX = 1, 30     # rozsah rýchlosti v m/s
HMOTNOST_PREDVOLENA = 2.0  # kg


def generuj_rychlosti(pocet=POCET_HODNOT, v_min=V_MIN, v_max=V_MAX):
    """1. bod zadania - pole vstupných hodnôt (náhodné rýchlosti v m/s)."""
    return [round(random.uniform(v_min, v_max), 2) for _ in range(pocet)]


def zorad(hodnoty):
    """2. bod zadania - operácia č. 1: zoradenie od najmenšej po najväčšiu."""
    return sorted(hodnoty)


def statistika(hodnoty):
    """2. bod zadania - operácie č. 2-4: minimum, maximum a priemer."""
    return {
        "min": min(hodnoty),
        "max": max(hodnoty),
        "priemer": sum(hodnoty) / len(hodnoty),
    }


def kineticka_energia(m, v):
    """3. bod zadania - vzorec Ek = 1/2 * m * v^2  [J]."""
    return 0.5 * m * v ** 2


def vypocitaj_energie(rychlosti, m):
    """Výpočet Ek pre celé pole rýchlostí."""
    return [kineticka_energia(m, v) for v in rychlosti]


def na_cislo(text):
    """Prevod textu z políčka na číslo (akceptuje aj čiarku: 2,5)."""
    cislo = float(text.strip().replace(",", "."))
    if not math.isfinite(cislo):
        raise ValueError("Číslo musí byť konečné.")
    return cislo
