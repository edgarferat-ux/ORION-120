"""Génération des coordonnées d'un profil NACA 4 chiffres symétrique (ex: NACA 0009)."""
from pathlib import Path

import numpy as np

def generate_naca0009():
    t = 0.09
    n = 65
    beta = np.linspace(0, np.pi, n)
    x = 0.5 * (1 - np.cos(beta))
    yt = 5 * t * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2 + 0.2843 * x**3 - 0.1015 * x**4)

    # Ordre XFoil standard : intrados/extrados de bord de fuite (x=1) à bord d'attaque (x=0) puis bord de fuite
    xu = x[::-1]
    yu = yt[::-1]
    xl = x[1:]
    yl = -yt[1:]

    x_all = np.concatenate([xu, xl])
    y_all = np.concatenate([yu, yl])

    path = Path(__file__).resolve().parent.parent / "profils" / "naca0009.dat"
    with open(path, "w", encoding="utf-8") as f:
        f.write("NACA 0009\n")
        for xi, yi in zip(x_all, y_all):
            f.write(f"  {xi:8.5f}  {yi:8.5f}\n")
    print(f"NACA 0009 généré dans {path}")

if __name__ == "__main__":
    generate_naca0009()
