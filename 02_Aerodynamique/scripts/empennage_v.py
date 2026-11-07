"""
ORION-120 - Dimensionnement de l'empennage en V.

Méthode : coefficients de volume (profondeur VH, dérive VV) pour trouver les
surfaces horizontale et verticale équivalentes, puis méthode de Purser et Campbell
(NACA Report 823) pour passer à un empennage en V :
    S_V = S_h + S_v        et        tan(Γ) = sqrt(S_v / S_h)
Γ est l'angle de chaque panneau par rapport à l'horizontale.
À vérifier ensuite dans XFLR5 (marge statique et stabilité dynamique).
"""
import math

import parametres as p


def main():
    geo = p.geometrie_aile()
    S, cma, b, lt = geo["S"], geo["CMA"], p.ENVERGURE, p.BRAS_LEVIER_EMPENNAGE

    S_h = p.VH * S * cma / lt
    S_v = p.VV * S * b / lt
    S_V = S_h + S_v
    gamma = math.degrees(math.atan(math.sqrt(S_v / S_h)))

    print("\n=== ORION-120 : empennage en V ===")
    print(f"  Surface profondeur équivalente S_h  {S_h*1e4:.0f} cm²")
    print(f"  Surface dérive équivalente S_v      {S_v*1e4:.0f} cm²")
    print(f"  Surface totale du V                 {S_V*1e4:.0f} cm² ({S_V*1e4/2:.0f} cm² par panneau)")
    print(f"  Angle des panneaux Γ                {gamma:.1f}° (angle entre les panneaux : {180-2*gamma:.0f}°)")
    print(f"  Rapport S_V / S_aile                {S_V/S*100:.1f} %")


if __name__ == "__main__":
    main()
