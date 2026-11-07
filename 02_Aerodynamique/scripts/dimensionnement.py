"""
ORION-120 - Dimensionnement préliminaire et performances.

Calcule : géométrie de l'aile, charge alaire, vitesse de décrochage,
nombres de Reynolds, polaire parabolique, puissance requise, autonomie.
Sorties : tableau console + figures dans ../resultats/
"""
import math
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

import parametres as p

RESULTATS = Path(__file__).resolve().parent.parent / "resultats"
RESULTATS.mkdir(exist_ok=True)


def vitesse_pour_CL(CL, W, S):
    return math.sqrt(2 * W / (p.RHO * S * CL))


def main():
    geo = p.geometrie_aile()
    S, AR, cma = geo["S"], geo["AR"], geo["CMA"]
    W = p.poids_N()
    k = p.k_induit()

    # Décrochage et vitesses caractéristiques
    Vs = vitesse_pour_CL(p.CL_MAX, W, S)
    CL_finesse_max = math.sqrt(p.CD0 / k)
    finesse_max = 1 / (2 * math.sqrt(p.CD0 * k))
    V_finesse_max = vitesse_pour_CL(CL_finesse_max, W, S)
    CL_puiss_min = math.sqrt(3 * p.CD0 / k)
    # Si le CL de puissance minimale dépasse le CL utilisable, on se limite à 1,2 x Vs
    V_puiss_min = max(vitesse_pour_CL(min(CL_puiss_min, p.CL_MAX), W, S), 1.2 * Vs)

    # Courbes de puissance
    V = np.linspace(Vs, 25, 200)
    CL = 2 * W / (p.RHO * S * V**2)
    CD = p.CD0 + k * CL**2
    traînee = 0.5 * p.RHO * V**2 * S * CD
    P_req = traînee * V
    eta = p.RENDEMENT_HELICE * p.RENDEMENT_MOTEUR * p.RENDEMENT_CONTROLEUR
    P_elec = P_req / eta + p.PUISSANCE_AVIONIQUE_W
    E_utile_Wh = p.ENERGIE_BATTERIE_WH * p.DECHARGE_UTILE
    autonomie_min = E_utile_Wh / P_elec * 60

    # Marge opérationnelle : on ne vole jamais en croisière sous 1,3 x Vs (rafales, virages)
    autonomie_operationnelle = np.where(V >= 1.3 * Vs, autonomie_min, 0)
    i_best = int(np.argmax(autonomie_operationnelle))
    Re = lambda v, c: v * c / p.NU

    lignes = [
        ("Surface alaire S", f"{S:.4f} m² ({S*100:.1f} dm²)"),
        ("Allongement AR", f"{AR:.2f}"),
        ("Effilement", f"{geo['effilement']:.2f}"),
        ("Corde moyenne aéro (CMA)", f"{cma*1000:.1f} mm à y = {geo['y_CMA']*1000:.0f} mm"),
        ("Charge alaire", f"{p.MTOW_KG*1000/(S*100):.1f} g/dm²"),
        ("Vitesse de décrochage Vs", f"{Vs:.2f} m/s ({Vs*3.6:.0f} km/h)"),
        ("Finesse max (L/D)", f"{finesse_max:.1f} à {V_finesse_max:.1f} m/s (CL = {CL_finesse_max:.2f})"),
        ("CL de puissance min (théorique)", f"{CL_puiss_min:.2f} -> V retenue {V_puiss_min:.1f} m/s"),
        ("Re CMA à Vs / 12 m/s / 20 m/s", f"{Re(Vs,cma):,.0f} / {Re(12,cma):,.0f} / {Re(20,cma):,.0f}"),
        ("Re saumon à Vs", f"{Re(Vs,p.CORDE_SAUMON):,.0f}"),
        ("Rendement global de propulsion", f"{eta:.2f}"),
        ("Autonomie max (V >= 1,3 Vs)", f"{autonomie_min[i_best]:.0f} min à {V[i_best]:.1f} m/s"),
        ("Poussée statique mini (T/W)", f"{p.POUSSEE_SUR_POIDS*p.MTOW_KG*1000:.0f} g"),
    ]
    print("\n=== ORION-120 : dimensionnement préliminaire ===")
    for nom, val in lignes:
        print(f"  {nom:<34} {val}")

    # Figures
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(V, P_req, label="Puissance aéro requise")
    ax[0].plot(V, P_elec, label="Puissance électrique (avec avionique)")
    ax[0].axvline(Vs, ls="--", c="r", label="Vs")
    ax[0].set(xlabel="Vitesse (m/s)", ylabel="Puissance (W)", title="Courbes de puissance")
    ax[0].grid(True); ax[0].legend()
    ax[1].plot(V, autonomie_min, c="g")
    ax[1].axhline(30, ls="--", c="k", label="Exigence EX-05 : 30 min")
    ax[1].set(xlabel="Vitesse (m/s)", ylabel="Autonomie (min)", title="Autonomie estimée")
    ax[1].grid(True); ax[1].legend()
    fig.suptitle(f"ORION-120 | MTOW {p.MTOW_KG} kg | CD0 {p.CD0} | e {p.OSWALD}")
    fig.tight_layout()
    fig.savefig(RESULTATS / "performances.png", dpi=200)

    # Polaire
    CLp = np.linspace(0, p.CL_MAX, 100)
    fig2, ax2 = plt.subplots(figsize=(6, 4.5))
    ax2.plot(p.CD0 + k * CLp**2, CLp)
    ax2.set(xlabel="CD", ylabel="CL", title="Polaire parabolique estimée (avion complet)")
    ax2.grid(True)
    fig2.tight_layout()
    fig2.savefig(RESULTATS / "polaire_estimee.png", dpi=200)
    print(f"\n  Figures enregistrées dans {RESULTATS}")


if __name__ == "__main__":
    main()
