"""
ORION-120 - Vérification en flexion des tubes/clés d'ailes imprimés en 3D.

Hypothèses (prudentes) :
- Portance elliptique : l(y) = (4 L_demi / (π s)) sqrt(1 - (y/s)²).
- On néglige l'allègement dû au poids de l'aile, ce qui va dans le sens de la sécurité.
- Tout l'effort de flexion passe par les tubes imprimés (la peau LW-PLA ne participe pas).
- Tubes imprimés À PLAT (horizontalement) en PLA+ : couches parallèles à l'envergure,
  avec méplat inférieur anti-rotation (évite le délaminage en traction inter-couches).
"""
import math
import numpy as np

import parametres as p


def moment_et_tranchant(y_m: float, W_N: float, n_g: float) -> tuple[float, float]:
    """Retourne (effort tranchant V en N, moment fléchissant M en N.m) à la cote y_m."""
    s = p.ENVERGURE / 2.0
    L_demi = n_g * W_N / 2.0
    ys = np.linspace(y_m, s, 600)
    l_y = (4 * L_demi / (math.pi * s)) * np.sqrt(np.maximum(0.0, 1.0 - (ys / s) ** 2))
    V = float(np.trapezoid(l_y, ys))
    M = float(np.trapezoid(l_y * (ys - y_m), ys))
    return V, M


def main():
    W = p.poids_N()
    n_ext = p.FACTEUR_CHARGE_LIMITE * p.COEF_SECURITE

    stations = [
        ("Emplanture (y = 0 mm)", 0.00, p.LONGERON_D_EXT_MM, p.LONGERON_D_INT_MM),
        ("Jonction 1-2 (y = 200 mm)", 0.20, p.LONGERON_MID_D_EXT_MM, p.LONGERON_MID_D_INT_MM),
        ("Jonction 2-3 (y = 400 mm)", 0.40, p.LONGERON_TIP_D_EXT_MM, p.LONGERON_TIP_D_INT_MM),
    ]

    print("\n=== ORION-120 : clés d'ailes imprimées 3D (PLA+ à plat) ===")
    print(f"  Facteur de charge extrême : {n_ext:.1f} g | Contrainte adm. : {p.CONTRAINTE_ADM_LONGERON_MPA:.0f} MPa")
    toutes_ok = True
    for nom, y_m, D, d in stations:
        V, M = moment_et_tranchant(y_m, W, n_ext)
        I = p.inertie_tube(D, d)
        sigma = (M * 1000.0) * (D / 2.0) / I
        marge = p.CONTRAINTE_ADM_LONGERON_MPA / sigma - 1.0
        if marge <= 0:
            toutes_ok = False
        print(
            f"  {nom:<28} Tube Ø{D:.0f}/{d:.0f} mm | V={V:5.1f} N | M={M:5.2f} N.m | "
            f"I={I:6.0f} mm⁴ | σ={sigma:4.1f} MPa | marge {marge*100:+.0f} %"
        )

    # Alternative : tube carré creux 14x14 (paroi 3,5 mm, trou 7x7 mm) à l'emplanture
    I_carre = (14.0**4 - 7.0**4) / 12.0
    _, M0 = moment_et_tranchant(0.0, W, n_ext)
    sig_carre = (M0 * 1000.0) * 7.0 / I_carre
    print(
        f"  Option emplanture carrée     14x14/7x7 mm | M={M0:5.2f} N.m | I={I_carre:6.0f} mm⁴ | "
        f"σ={sig_carre:4.1f} MPa | marge {(p.CONTRAINTE_ADM_LONGERON_MPA/sig_carre - 1)*100:+.0f} %"
    )
    print("  -> OK" if toutes_ok else "  -> NON CONFORME : augmenter le diamètre des tubes")


if __name__ == "__main__":
    main()
