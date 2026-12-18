"""
ORION-120 - Scénarios de batterie : impact sur la masse, le décrochage, l'autonomie et la structure.

Réutilise parametres.py. Masse de base = bilan de masse actualisé (structure imprimée
sans tubes carbone : ~905 g hors batterie, soit 1 065 g avec pack référence 3S 3000 mAh).
On ajoute +20 g pour le passage à un moteur 2814 + ESC 40 A dès qu'on passe en 4S ou > 1,15 kg.
"""
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import parametres as p

RESULTATS = Path(__file__).resolve().parent.parent / "resultats"
RESULTATS.mkdir(exist_ok=True)

MASSE_BASE_SANS_BATTERIE_G = 905         # airframe LW-PLA + tubes imprimés + avionique complète
SURPOIDS_MOTEUR_2814_G = 20              # moteur 2814 + contrôleur 40 A + hélice repliable 9"

# (nom, énergie Wh, masse pack g, surpoids moteur g)
SCENARIOS = [
    ("Référence : Li-ion 3S1P 3000 mAh", 33.3, 160, 0),
    ("Li-ion 3S1P 4200 mAh (P42A)", 46.6, 215, 0),
    ("Li-ion 4S1P 4200 mAh (P42A)", 62.2, 285, SURPOIDS_MOTEUR_2814_G),
    ("Li-ion 3S2P 8400 mAh (P42A)", 93.2, 430, SURPOIDS_MOTEUR_2814_G),
    ("Li-ion 4S2P 8400 mAh (P42A)", 124.3, 565, SURPOIDS_MOTEUR_2814_G),
]

ETA = p.RENDEMENT_HELICE * p.RENDEMENT_MOTEUR * p.RENDEMENT_CONTROLEUR


def evaluer(energie_wh, masse_batt_g, surpoids_g):
    masse_kg = (MASSE_BASE_SANS_BATTERIE_G + masse_batt_g + surpoids_g) / 1000
    W = masse_kg * p.G
    geo = p.geometrie_aile()
    S, k = geo["S"], p.k_induit()

    Vs = math.sqrt(2 * W / (p.RHO * S * p.CL_MAX))
    V = np.linspace(Vs * 1.3, 25, 400)
    CL = 2 * W / (p.RHO * S * V**2)
    CD = p.CD0 + k * CL**2
    P_aero = 0.5 * p.RHO * V**3 * S * CD
    P_elec = P_aero / ETA + p.PUISSANCE_AVIONIQUE_W
    autonomie = energie_wh * p.DECHARGE_UTILE / P_elec * 60
    i = int(np.argmax(autonomie))

    # Tube principal emplanture (PLA+ Ø14/6 mm à 6 g extrême)
    n_ext = p.FACTEUR_CHARGE_LIMITE * p.COEF_SECURITE
    s = p.ENVERGURE / 2
    M = n_ext * W / 2 * (4 * s / (3 * math.pi)) * 1000
    I = p.inertie_tube(p.LONGERON_D_EXT_MM, p.LONGERON_D_INT_MM)
    sigma = M * (p.LONGERON_D_EXT_MM / 2) / I

    V_cr = np.linspace(Vs, 25, 400)
    P_cr = (0.5 * p.RHO * V_cr**3 * S * (p.CD0 + k * (2 * W / (p.RHO * S * V_cr**2))**2)) / ETA + p.PUISSANCE_AVIONIQUE_W
    auto_12 = float(np.interp(12.0, V_cr, energie_wh * p.DECHARGE_UTILE / P_cr * 60)) if 12.0 >= 1.2 * Vs else float("nan")

    return {
        "masse_g": masse_kg * 1000,
        "charge_alaire": masse_kg * 1000 / (S * 100),
        "Vs": Vs,
        "V_best": V[i],
        "autonomie_max": autonomie[i],
        "autonomie_12": auto_12,
        "sigma": sigma,
        "marge_long": p.CONTRAINTE_ADM_LONGERON_MPA / sigma - 1,
        "poussee_min_g": p.POUSSEE_SUR_POIDS * masse_kg * 1000,
    }


def main():
    print("\n=== ORION-120 : scénarios batterie (avionique = {:.0f} W, tube PLA+ Ø{:.0f}/{:.0f} mm) ===".format(
        p.PUISSANCE_AVIONIQUE_W, p.LONGERON_D_EXT_MM, p.LONGERON_D_INT_MM
    ))
    print(f"{'Scénario':<34}{'Masse':>7}{'g/dm²':>7}{'Vs':>6}{'Auto max':>10}{'Auto 12m/s':>11}{'σ MPa':>7}{'Marge':>7}")
    res = []
    for nom, e, mb, sp in SCENARIOS:
        r = evaluer(e, mb, sp)
        res.append((nom, r))
        flag = "" if (r["masse_g"] <= p.MTOW_KG * 1000 and r["Vs"] <= 10.0) else "  <- hors EX-03/EX-08"
        a12 = f"{r['autonomie_12']:>8.0f}min" if not math.isnan(r["autonomie_12"]) else f"{'N/A':>11}"
        print(f"{nom:<34}{r['masse_g']:>6.0f}g{r['charge_alaire']:>7.1f}{r['Vs']:>5.1f} "
              f"{r['autonomie_max']:>7.0f}min{a12}{r['sigma']:>7.1f}{r['marge_long']*100:>6.0f}%{flag}")

    S = p.geometrie_aile()["S"]
    m_max = 10.0**2 * p.RHO * S * p.CL_MAX / 2 / p.G
    print(f"\n  Masse max pour Vs <= 10 m/s (EX-08) : {m_max*1000:.0f} g")

    # Figure synthétique
    noms = [n.replace("Li-ion ", "").replace("Référence : ", "Réf. ") for n, _ in res]
    masses = [r["masse_g"] for _, r in res]
    autos = [r["autonomie_max"] for _, r in res]
    vs_list = [r["Vs"] for _, r in res]

    fig, ax1 = plt.subplots(figsize=(9.5, 4.6))
    x = np.arange(len(noms))
    w = 0.35
    b1 = ax1.bar(x - w / 2, autos, w, color="#2ca02c", label="Autonomie théorique max (min)")
    ax1.axhline(30, ls="--", c="k", lw=1, label="Exigence EX-05 (30 min)")
    ax1.set_ylabel("Autonomie théorique (min)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(noms, rotation=15, ha="right", fontsize=8.5)

    ax2 = ax1.twinx()
    b2 = ax2.bar(x + w / 2, masses, w, color="#1f77b4", alpha=0.8, label="Masse totale avion (g)")
    ax2.axhline(p.MTOW_KG * 1000, ls=":", c="r", lw=1.2, label="EX-03 (1 100 g)")
    ax2.axhline(m_max * 1000, ls="-.", c="darkorange", lw=1.2, label=f"Limite Vs≤10 m/s ({m_max*1000:.0f} g)")
    ax2.set_ylabel("Masse avion (g)")
    ax2.set_ylim(0, 1750)

    for bar, v in zip(b2, vs_list):
        ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 25, f"Vs={v:.1f}", ha="center", fontsize=7.5)

    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=8)
    ax1.grid(True, axis="y", alpha=0.3)
    fig.suptitle(f"ORION-120 — Impact de la batterie sur masse, décrochage et autonomie (avionique {p.PUISSANCE_AVIONIQUE_W:.0f} W)")
    fig.tight_layout()
    fig.savefig(RESULTATS / "scenarios_batterie.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
