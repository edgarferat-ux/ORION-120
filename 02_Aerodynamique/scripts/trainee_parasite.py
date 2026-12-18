"""
ORION-120 - Estimation analytique de la traînée parasite (CD0) par décomposition.

Méthode de Raymer / Sadraey appliquée au régime de croisière (12 m/s) :
- Aile : intégration du Cd minimum/croisière 2D (SD7037 sous XFLR5, Re = 80k-140k)
  majoré pour les défauts de surface de l'impression 3D (stries, joints, jeux ailerons).
- Empennage en V : NACA 0009 (Re = 80k-100k sous XFLR5), rapporté à S_aile.
- Fuselage pod et poutre : traînée de frottement turbulent + facteur de forme (FF)
  + traînée supplémentaire de caméra FPV, antennes et refroidissement.
"""
import math

import parametres as p


def cf_turbulent(Re: float) -> float:
    """Formule de Prandtl-Schlichting (écoulement turbulent)."""
    return 0.455 / (math.log10(Re) ** 2.58)


def main():
    geo = p.geometrie_aile()
    S = geo["S"]
    V = 12.0  # m/s, croisière nominale

    # 1. Aile (profil SD7037 : Cd0_2D ~ 0,0116 à Re=140k, ~0,015 à Re=80k -> moyenne 0,0130)
    # Majoration +20 % pour stries LW-PLA, joints des 3 tronçons et fentes d'ailerons
    cd_aile_lisse = 0.0130
    k_surface_3d = 1.20
    cd0_aile = cd_aile_lisse * k_surface_3d  # ~ 0,0156

    # 2. Empennage en V (NACA 0009 : Cd0_2D ~ 0,0125 à Re=80k-100k, surface 0,0525 m²)
    S_V = 0.0525  # V retenu CAO/XFLR5 : 2 x (130+80)/2 x 250 mm ; 0,0423 = minimum de empennage_v.py
    cd_v_lisse = 0.0125
    cd0_empennage = cd_v_lisse * 1.15 * (S_V / S)  # ~ 0,0038

    # 3. Fuselage pod (L = 0,38 m, largeur 0,060 m, hauteur 0,065 m -> d_eq = 0,070 m)
    L_pod = 0.38
    d_eq = math.sqrt(4 * (0.060 * 0.065) / math.pi)
    f_pod = L_pod / d_eq
    FF_pod = 1 + 60 / (f_pod**3) + f_pod / 400
    Re_pod = V * L_pod / p.NU
    S_wet_pod = 0.062  # m² (enveloppe profilée)
    cd0_pod_lisse = cf_turbulent(Re_pod) * FF_pod * (S_wet_pod / S)
    # Surcroît caméra FPV + refroidissement ESC/VTX + trappe
    cd0_pod = cd0_pod_lisse * 1.20 + 0.0045

    # 4. Poutre arrière (tube Ø24 mm x 0,50 m si imprimé, ou Ø10 mm carbone) + antennes + guignols
    S_wet_poutre = math.pi * 0.024 * 0.45
    Re_poutre = V * 0.45 / p.NU
    cd0_poutre = cf_turbulent(Re_poutre) * 1.05 * (S_wet_poutre / S)
    cd0_divers = 0.0055  # interférences aile-fuselage + tringlerie + antennes + hélice repliée/moteur

    cd0_total = cd0_aile + cd0_empennage + cd0_pod + cd0_poutre + cd0_divers

    print("\n=== ORION-120 : bilan analytique de traînée parasite (V = 12 m/s) ===")
    lignes = [
        ("Aile (SD7037 + rugosité 3D +20 %)", cd0_aile),
        ("Empennage en V (NACA 0009, SV=525 cm²)", cd0_empennage),
        ("Fuselage pod (frottement + forme + FPV)", cd0_pod),
        ("Poutre arrière (tube Ø24 mm)", cd0_poutre),
        ("Interférences, guignols, antennes, moteur", cd0_divers),
    ]
    for nom, val in lignes:
        print(f"  {nom:<44} {val:.4f} ({val/cd0_total*100:4.1f} %)")
    print(f"  {'TOTAL CD0 estimé':<44} {cd0_total:.4f} (hypothèse parametres.py : {p.CD0:.4f})")


if __name__ == "__main__":
    main()
