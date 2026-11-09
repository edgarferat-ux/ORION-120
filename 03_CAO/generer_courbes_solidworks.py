"""
Génération des fichiers de coordonnées de profils au format compatible SolidWorks (.sldcrv / .txt X Y Z).
SolidWorks Curve Through XYZ Points requiert 3 colonnes séparées par des tabulations ou des espaces :
X (mm)   Y (mm)   Z (mm)
"""
from pathlib import Path

PROFILS_DIR = Path("c:/Users/edgar/OneDrive/Bureau/Antigrarrr/ORION-120/02_Aerodynamique/profils")
CAO_PROFILES_DIR = Path("c:/Users/edgar/OneDrive/Bureau/Antigrarrr/ORION-120/03_CAO/courbes_profils")
CAO_PROFILES_DIR.mkdir(parents=True, exist_ok=True)


def convertir_dat_en_solidworks_xyz(dat_path, out_path, chord_mm=100.0, z_offset_mm=0.0):
    with open(dat_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = [l.strip() for l in f if l.strip()]

    coords = []
    for l in lines[1:]:  # skip header
        parts = l.split()
        if len(parts) >= 2:
            try:
                x = float(parts[0])
                y = float(parts[1])
                coords.append((x, y))
            except ValueError:
                pass

    with open(out_path, "w", encoding="utf-8") as out:
        for x, y in coords:
            # Conversion vers mm avec échelle et position Z
            x_mm = x * chord_mm
            y_mm = y * chord_mm
            out.write(f"{x_mm:10.4f}\t{y_mm:10.4f}\t{z_offset_mm:10.4f}\n")


def main():
    # 1. SD7037 pour l'emplanture (chord = 200 mm)
    convertir_dat_en_solidworks_xyz(
        PROFILS_DIR / "sd7037.dat",
        CAO_PROFILES_DIR / "SD7037_chord200mm_emplanture.txt",
        chord_mm=200.0,
        z_offset_mm=0.0
    )

    # 2. SD7037 pour le saumon (chord = 130 mm)
    convertir_dat_en_solidworks_xyz(
        PROFILS_DIR / "sd7037.dat",
        CAO_PROFILES_DIR / "SD7037_chord130mm_saumon.txt",
        chord_mm=130.0,
        z_offset_mm=0.0
    )

    # 3. SD7037 unitaire normalisé (chord = 1 mm) pour mise à l'échelle libre dans SW
    convertir_dat_en_solidworks_xyz(
        PROFILS_DIR / "sd7037.dat",
        CAO_PROFILES_DIR / "SD7037_normalise_1mm.txt",
        chord_mm=1.0,
        z_offset_mm=0.0
    )

    # 4. NACA 0009 pour l'empennage (chord = 130 mm base, 80 mm saumon)
    convertir_dat_en_solidworks_xyz(
        PROFILS_DIR / "naca0009.dat",
        CAO_PROFILES_DIR / "NACA0009_chord130mm_baseV.txt",
        chord_mm=130.0,
        z_offset_mm=0.0
    )
    convertir_dat_en_solidworks_xyz(
        PROFILS_DIR / "naca0009.dat",
        CAO_PROFILES_DIR / "NACA0009_chord80mm_saumonV.txt",
        chord_mm=80.0,
        z_offset_mm=0.0
    )

    print("Fichiers de courbes SolidWorks (.txt X Y Z) générés avec succès dans 03_CAO/courbes_profils/ !")


if __name__ == "__main__":
    main()
