# ORION-120 — Drone d'observation à voilure fixe imprimé en 3D

> Projet personnel d'ingénierie : conception, dimensionnement aérodynamique, fabrication et essais en vol d'un drone FPV d'endurance de 1,2 m d'envergure.

**Auteur :** Edgar Ferat · **Début :** novembre 2026 · **Statut :** Phase 2 terminée (Aérodynamique XFLR5 validée) / Phase 3 (CAO SolidWorks) & Dimensionnement propulsion/batterie

---

## Objectif

Concevoir **de A à Z** un avion monoplan imprimé en 3D, capable de voler **au moins 30 min** en vol FPV (pilotage par retour vidéo), en suivant une démarche d'ingénieur : cahier des charges chiffré → choix de conception justifiés → étude aéro complète → fabrication → essais en vol qui confrontent la théorie à la mesure.

## Architecture retenue

| Élément | Choix | Justification |
|---|---|---|
| Configuration | Monoplan aile haute, cabine + poutre carbone | Stabilité, champ de vision de la caméra |
| Empennage | En V | 2 gouvernes au lieu de 3, moins de masse et de traînée |
| Propulsion | Électrique, hélice propulsive (à l'arrière) | Champ de vision de la caméra dégagé |
| Structure | LW-PLA (PLA allégé) + longeron en tube carbone | Léger, réparable, imprimable sur un plateau de 220 mm |
| Avionique | Contrôleur de vol sous INAV + GPS | Vol stabilisé, retour au départ automatique en cas de perte de liaison |

Détails : [Matrice de décision](01_Etude_Preliminaire/Matrice_decision.md)

## Premiers résultats (dimensionnement préliminaire)

| Grandeur | Valeur |
|---|---|
| Envergure / surface alaire | 1,20 m / 19,8 dm² |
| Allongement | 7,3 |
| Masse max visée | 1,10 kg |
| Charge alaire | 55,6 g/dm² |
| Vitesse de décrochage | 9,0 m/s (32 km/h) |
| Finesse max estimée | 11,4 |
| Autonomie estimée | ≈ 52 min (théorique, à confirmer en vol) |

Détails : [Note de dimensionnement](02_Aerodynamique/Note_dimensionnement.md)

## Organisation du dépôt

```
ORION-120/
├── 00_Gestion_Projet/      Cahier des charges, planning, budget, AMDEC, journal de bord
├── 01_Etude_Preliminaire/  Comparaison avec l'existant, matrices de décision
├── 02_Aerodynamique/       Scripts Python, études XFLR5, profils, résultats
├── 03_CAO/                 Modèles 3D (Fusion 360 ou Onshape), plans
├── 04_Structure/           Calculs et essais de structure, réglages d'impression
├── 05_Avionique/           Schéma de câblage, configuration INAV
├── 06_Essais/              Protocoles et comptes rendus d'essais au sol et en vol
├── 07_Rapport/             Rapport technique (PDF)
└── 08_Communication/       Poster A3, page portfolio, photos et vidéos
```

## Démarche (cycle en V simplifié)

```mermaid
flowchart LR
    A[Cahier des charges] --> B[Étude préliminaire]
    B --> C[Étude aéro détaillée]
    C --> D[CAO et structure]
    D --> E[Fabrication]
    E --> F[Essais au sol]
    F --> G[Essais en vol]
    G -.vérifie.-> A
    F -.vérifie.-> D
```

## Relancer les calculs

```bash
pip install -r requirements.txt
cd 02_Aerodynamique/scripts
python run_all.py
```

Toutes les hypothèses sont centralisées dans [`parametres.py`](02_Aerodynamique/scripts/parametres.py).

## Outils

Python (NumPy, Matplotlib) · XFLR5 (XFoil, VLM2) · Dassault Systèmes SolidWorks · Logiciel de découpe 3D (Cura, PrusaSlicer ou Bambu Studio) · INAV Configurator · Git / GitHub

