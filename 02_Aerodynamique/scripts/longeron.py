"""
ORION-120 - Vérification du longeron (tube carbone) en flexion.

Hypothèses (prudentes) :
- Portance répartie de façon elliptique : la portance d'une demi-aile s'applique
  à 4s/(3π) de l'emplanture (s = demi-envergure).
- On néglige l'allègement dû au poids de l'aile, ce qui va dans le sens de la sécurité.
- Tout l'effort de flexion passe par le tube ; la peau imprimée ne participe pas.
"""
import math

import parametres as p


def main():
    W = p.poids_N()
    n_ext = p.FACTEUR_CHARGE_LIMITE * p.COEF_SECURITE
    s = p.ENVERGURE / 2
    L_demi = n_ext * W / 2
    bras = 4 * s / (3 * math.pi)
    M = L_demi * bras * 1000  # N.mm

    D, d = p.LONGERON_D_EXT_MM, p.LONGERON_D_INT_MM
    I = math.pi * (D**4 - d**4) / 64
    sigma = M * (D / 2) / I
    marge = p.CONTRAINTE_ADM_CARBONE_MPA / sigma - 1

    print("\n=== ORION-120 : longeron ===")
    print(f"  Facteur de charge extrême           {n_ext:.1f} g")
    print(f"  Moment à l'emplanture               {M/1000:.2f} N.m")
    print(f"  Tube Ø{D:.0f}/{d:.0f} mm : I = {I:.0f} mm⁴, contrainte = {sigma:.0f} MPa")
    print(f"  Marge de sécurité (admissible {p.CONTRAINTE_ADM_CARBONE_MPA:.0f} MPa) : {marge*100:+.0f} %")
    print("  -> OK" if marge > 0 else "  -> NON CONFORME : augmenter le diamètre du tube")


if __name__ == "__main__":
    main()
