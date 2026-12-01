"""Vykreslenie grafu: pôvodné (modrá) aj vypočítané (červená) hodnoty v jednom grafe."""
from vypocty import statistika

MODRA = "blue"
CERVENA = "red"


def vykresli_graf(fig, rychlosti, energie):
    """Prekreslí graf do danej matplotlib Figure.

    Pôvodné hodnoty (rýchlosť v)  -> modrá čiara, ľavá os
    Vypočítané hodnoty (energia Ek) -> červená čiara, pravá os
    Legenda má VŽDY pevné miesto (vľavo hore), preto neskáče pri nových číslach.
    """
    fig.clear()
    ax1 = fig.add_subplot(111)
    ax2 = ax1.twinx()  # druhá os Y, lebo v [m/s] a Ek [J] majú iné rozsahy

    x = list(range(1, len(rychlosti) + 1))

    c1, = ax1.plot(x, rychlosti, color=MODRA, marker="o", markersize=3,
                   linewidth=1.6, label="v - rýchlosť [m/s] (pôvodné)")
    c2, = ax2.plot(x, energie, color=CERVENA, marker="o", markersize=3,
                   linewidth=1.6, label="Ek - energia [J] (vypočítané)")

    ax1.set_title("Pôvodné a vypočítané hodnoty: Ek = ½ · m · v²")
    ax1.set_xlabel("Poradie hodnoty")
    ax1.set_ylabel("Rýchlosť v [m/s]", color=MODRA)
    ax2.set_ylabel("Kinetická energia Ek [J]", color=CERVENA)
    ax1.tick_params(axis="y", colors=MODRA)
    ax2.tick_params(axis="y", colors=CERVENA)
    ax1.grid(True, alpha=0.3)

    # rezerva hore (30 %), aby legenda nikdy neprekrývala čiary
    ax1.set_ylim(0, statistika(rychlosti)["max"] * 1.3)
    ax2.set_ylim(0, statistika(energie)["max"] * 1.3)

    # pevná poloha legendy (nie "best", ktoré by menilo miesto)
    ax1.legend(handles=[c1, c2], loc="upper left", fontsize=8)

    fig.tight_layout()
