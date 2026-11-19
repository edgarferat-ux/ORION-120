"""
ORION-120 - Scénarios de batterie : impact sur la masse, le décrochage, l'autonomie et le longeron.

Réutilise parametres.py. Masse de base = bilan de masse de la note de dimensionnement
(1015 g avec batterie 160 g). On remplace la batterie, et on ajoute le surpoids de la
motorisation plus puissante (2814 au lieu de 2212) quand le scénario l'exige.

Hypothèses à confirmer à l'achat (masses/énergies annoncées par les vendeurs) :
- Cellules Molicel P42A : 4,2 Ah, 3,6 V nominal, ~68 g (pack fini : +10 à 15 g de câblage).
- Rendement global moteur+hélice+contrôleur identique à parametres.py (0,456).
"""
import math

import numpy as np

import parametres as p

MASSE_BASE_SANS_BATTERIE_G = 1015 - 160  # bilan de masse de la note de dimensionnement
SURPOIDS_MOTEUR_2814_G = 20              # 2814 + contrôleur 40 A + hélice 9", estimation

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

    # Longeron : contrainte proportionnelle à la masse (6 g extrême), géométrie inchangée
    n_ext = p.FACTEUR_CHARGE_LIMITE * p.COEF_SECURITE
    s = p.ENVERGURE / 2
    M = n_ext * W / 2 * (4 * s / (3 * math.pi)) * 1000
    D, d = p.LONGERON_D_EXT_MM, p.LONGERON_D_INT_MM
    I = math.pi * (D**4 - d**4) / 64
    sigma = M * (D / 2) / I

    return {
        "masse_g": masse_kg * 1000,
        "charge_alaire": masse_kg * 1000 / (S * 100),
        "Vs": Vs,
        "V_best": V[i],
        "autonomie_max": autonomie[i],
        "autonomie_12": float(np.interp(12.0, V, autonomie)),
        "sigma": sigma,
        "marge_long": p.CONTRAINTE_ADM_CARBONE_MPA / sigma - 1,
        "poussee_min_g": p.POUSSEE_SUR_POIDS * masse_kg * 1000,
    }


def main():
    print(f"{'Scénario':<36}{'Masse':>7}{'g/dm²':>7}{'Vs':>6}{'Auto max':>10}{'Auto 12m/s':>11}{'σ MPa':>7}{'Marge':>7}")
    for nom, e, mb, sp in SCENARIOS:
        r = evaluer(e, mb, sp)
        flag = "" if (r["masse_g"] <= p.MTOW_KG * 1000 and r["Vs"] <= 10.0) else "  <- hors EX-03/EX-08"
        print(f"{nom:<36}{r['masse_g']:>6.0f}g{r['charge_alaire']:>7.1f}{r['Vs']:>5.1f} "
              f"{r['autonomie_max']:>7.0f}min{r['autonomie_12']:>9.0f}min{r['sigma']:>7.0f}{r['marge_long']*100:>6.0f}%{flag}")

    # Masse maximale compatible avec Vs <= 10 m/s (EX-08)
    S = p.geometrie_aile()["S"]
    m_max = 10.0**2 * p.RHO * S * p.CL_MAX / 2 / p.G
    print(f"\nMasse max pour Vs <= 10 m/s (EX-08) : {m_max*1000:.0f} g")


if __name__ == "__main__":
    main()
