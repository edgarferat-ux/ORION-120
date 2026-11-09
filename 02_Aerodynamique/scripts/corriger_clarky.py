"""Correction du format de coordonnées pour Clark Y (conversion vers format continu Selig)."""
from pathlib import Path

path = Path("c:/Users/edgar/OneDrive/Bureau/Antigrarrr/ORION-120/02_Aerodynamique/profils/clarky.dat")
with open(path, "r", encoding="utf-8") as f:
    lines = [l.strip() for l in f if l.strip()]

name = lines[0]
header = lines[1].split()
n_up = int(float(header[0]))
n_low = int(float(header[1]))

coords = []
for l in lines[2:]:
    parts = l.split()
    if len(parts) == 2:
        try:
            coords.append((float(parts[0]), float(parts[1])))
        except:
            pass

upper = coords[:n_up]
lower = coords[n_up:n_up+n_low]

# Bord de fuite (x=1) -> bord d'attaque (x=0) -> bord de fuite (x=1)
if upper[0][0] < upper[-1][0]:
    upper_selig = upper[::-1]
else:
    upper_selig = upper

if lower[0][0] < lower[-1][0]:
    lower_selig = lower
else:
    lower_selig = lower[::-1]

if abs(upper_selig[-1][0] - lower_selig[0][0]) < 1e-4:
    all_coords = upper_selig + lower_selig[1:]
else:
    all_coords = upper_selig + lower_selig

with open(path, "w", encoding="utf-8") as f:
    f.write("CLARK Y\n")
    for x, y in all_coords:
        f.write(f"  {x:8.5f}  {y:8.5f}\n")

print(f"Clark Y corrigé : {len(all_coords)} points ordonnés du bord de fuite au bord d'attaque puis bord de fuite.")
