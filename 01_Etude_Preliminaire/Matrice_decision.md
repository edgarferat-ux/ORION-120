# Matrices de décision — ORION-120

Méthode : chaque option reçoit une note de 1 à 5 par critère, multipliée par le poids du critère. L'option qui a le meilleur total est retenue, **sauf si elle ne respecte pas une exigence obligatoire**.

## 1. Configuration empennage et propulsion

| Critère (poids) | Classique + hélice avant | **V + hélice propulsive** | Aile volante + hélice propulsive |
|---|---|---|---|
| Champ de vision caméra (5) | 2 | 5 | 5 |
| Stabilité, facilité de pilotage (4) | 5 | 4 | 2 |
| Masse et traînée (3) | 3 | 4 | 5 |
| Simplicité de conception (3) | 5 | 3 | 3 |
| Sécurité au lancer (4) | 4 | 3 | 3 |
| Intérêt pour l'étude aéro (2) | 3 | 5 | 4 |
| **Total** | **76** | **84** | **77** |

**Retenu : empennage en V et hélice propulsive.** Point faible à traiter : la sécurité au lancer (mode `NAV LAUNCH` INAV + poignée éloignée de l'hélice, AMDEC n° 2).

## 2. Logiciel de vol

| Critère (poids) | Betaflight | **INAV** | ArduPilot |
|---|---|---|---|
| Avion et empennage en V gérés nativement (5) | 2 | 5 | 5 |
| Retour au départ par GPS (5) | 2 | 5 | 5 |
| Facilité de prise en main (3) | 4 | 4 | 2 |
| Matériel compatible et prix (3) | 5 | 5 | 3 |
| **Total** | **47** | **77** | **65** |

**Retenu : INAV.** Même interface que Betaflight, mais conçu pour les avions. ArduPilot reste une piste pour une version 2 en vol autonome.

## 3. Batterie

| Critère (poids) | LiPo 3S 2200 mAh | **Li-ion 3S 3000–4200 mAh (Molicel P42A)** | Li-ion 4S 4200 mAh |
|---|---|---|---|
| Énergie par gramme (5) | 3 | 5 | 5 |
| Courant disponible pour la montée (3) | 5 | 3 *(P42A : 4)* | 4 |
| Sécurité et longévité (3) | 3 | 4 | 4 |
| Respect MTOW ≤ 1 100 g (EX-03) (4) | 5 | 4 *(1 065–1 120 g)* | 2 *(1 210 g)* |
| **Total** | **59** | **68** | **61** |

**Retenu : Li-ion Molicel P42A en 3S1P (4 200 mAh, ou 3 000 mAh pour garder marge sous 1 100 g).** Le passage en 4S reste possible en relevant EX-03 à 1 200–1 250 g (avec moteur 2814).

## 4. Profil d'aile (validé sous XFLR5 à Re = 140 000)

| Critère (poids) | Clark Y | **SD7037** | E387 | MH 32 |
|---|---|---|---|---|
| Finesse en croisière à C<sub>L</sub> ≈ 0,62 (5) | 3 *(47,8)* | **5 *(55,4)*** | 2 *(43,0, bulbe)* | **5 *(54,4)*** |
| Comportement et C<sub>L,max</sub> au décrochage (4) | 5 *(1,31)* | **4 *(1,26 doux)*** | 4 *(1,24)* | 2 *(1,14)* |
| Épaisseur pour clés d'ailes imprimées (4) | 5 *(11,7 %)* | **4 *(9,2 % = 18,4 mm)*** | 3 *(9,1 %)* | 3 *(8,7 %)* |
| Moment piqueur modéré C<sub>m</sub> (2) | 3 *(-0,090)* | **4 *(-0,078)*** | 3 *(-0,085)* | 5 *(-0,062)* |
| Facilité d'impression 3D (2) | 5 | **4** | 4 | 4 |
| **Total** | **71** | **73** | **52** | **63** |

**Retenu : SD7037** pour l'aile principale (et **NACA 0009** symétrique pour l'empennage en V). Voir [`Synthese_Aero_XFLR5.md`](../02_Aerodynamique/Synthese_Aero_XFLR5.md).

## 5. Architecture structurale de jonction d'ailes (décision projet du 19/11/2026)

| Critère (poids) | Tube carbone Ø8 mm | **Tubes imprimés 3D (PLA+ à plat, étagés Ø14→12→8)** |
|---|---|---|
| Autonomie et coût de fabrication (4) | 2 | **5** |
| Masse et raideur spécifique (4) | 5 *(38 g, 120 GPa)* | **3 *(119 g, 3,5 GPa)*** |
| Tenue à 6 g validée en RDM (EX-12) (5) | 5 *(+150 %)* | **4 *(+42 % à +292 %, sous réserve impression à plat)*** |
| Simplicité d'intégration CAO & démontage (3) | 4 | **5** *(méplat anti-rotation intégré)* |
| **Total** | **65** | **67** |

**Retenu : tubes/clés d'ailes 100 % imprimés en 3D (sans carbone).** Point de vigilance : impression **obligatoire à plat** et essais sur éprouvettes avant vol (voir [`Note_Structure_Impression3D.md`](../04_Structure/Note_Structure_Impression3D.md)).

## 6. Liaison vidéo FPV *(à trancher selon ton budget)*

| Critère (poids) | **Analogique (1 W)** | Walksnail Avatar HD | DJI O4 Air Unit |
|---|---|---|---|
| Respect du budget total ≤ 500 € (5) | **5 *(~70 €)*** | 2 *(~150 € + lunettes)* | 1 *(~250 € + lunettes)* |
| Masse embarquée (4) | **5 *(8–20 g)*** | 3 *(25 g)* | 2 *(35 g)* |
| Intégration OSD INAV (3) | **5** *(natif)* | **5** *(Canvas mode)* | 2 |
| Qualité d'image (3) | 2 | 4 | **5** |
| **Total** | **66** | **49** | **34** |

**Recommandation V1 : Analogique** pour tenir le budget et la masse ; la platine CAO prévoit de toute façon assez de place pour passer en Walksnail HD par la suite.
