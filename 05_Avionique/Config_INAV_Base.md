# Guide de configuration INAV — ORION-120

| Version | Date | Auteur | Statut |
|---|---|---|---|
| 0.1 | 20/11/2026 | Edgar Ferat | Base prête à charger au banc après câblage |

Ce document complète [Architecture_Avionique.md](Architecture_Avionique.md). Il donne les réglages exacts à appliquer dans **INAV Configurator** sur la carte **Matek F405-WING-V2** (cible `MATEKF405SE`).

---

## 1. Pré-requis avant de brancher la batterie

1. **Retirer l'hélice** tant que les réglages et essais au banc ne sont pas terminés.
2. Flasher la carte avec le firmware **INAV** (cible `MATEKF405SE`, version stable récente) via USB-C.
3. Vérifier sur l'onglet *Setup* que la flèche de la carte pointe bien vers l'avant (ou régler `Board Alignment` si la carte est pivotée).
4. Calibrer l'**accéléromètre** (6 positions) et le **magnétomètre** (loin de tout objet métallique / alimentation).

---

## 2. Mixage et sorties (empennage en V + ailerons)

Dans l'onglet **Mixer** :
- Plateforme : **Airplane**
- Modèle prédéfini : **Airplane V-Tail** (ou mixage manuel équivalent ci-dessous).

Affectation physique conforme à [Architecture_Avionique.md](Architecture_Avionique.md) :

| Sortie Matek | Fonction | Inversion / débattement initial |
|---|---|---|
| `S1` | Moteur brushless (ESC) | Protocole PWM standard 50 Hz ou DShot300 (selon ESC) |
| `S2` | Aileron gauche | ±12 à ±15° (à ajuster en mode `MANUAL` sur l'établi) |
| `S3` | Aileron droit | ±12 à ±15° |
| `S4` | Empennage en V gauche (*ruddervator* G) | Mixage Tangage + Lacet (±15 à ±18°) |
| `S5` | Empennage en V droit (*ruddervator* D) | Mixage Tangage + Lacet (±15 à ±18°) |

### Contrôle visuel obligatoire des gouvernes en mode `MANUAL` puis `ANGLE`
1. **Manche à cabrer (tirer vers soi) :** les **deux** volets du V montent ensemble.
2. **Manche à droite (lacet / palonnier à droite) :** le volet droit monte, le volet gauche descend (en vue de derrière, le bord de fuite pousse la queue vers la gauche pour tourner le nez à droite — ou selon convention de sens : vue de dessus, la dérive équivalente braque vers la droite ; vérifier soigneusement sur le V que l'effort latéral résultant pousse la queue à gauche !).
   - *Astuce sans erreur :* imagine chaque panneau rabattu à la verticale : pour tourner à droite, le bord de fuite doit pointer vers la droite. Donc sur un V ouvert vers le haut : **volet droit descend (pousse à droite), volet gauche monte (pousse à droite)** — vérifie toujours le vecteur de force résultant ! Si le lacet est inversé mais la profondeur bonne, permute simplement les deux servos `S4` et `S5` ou inverse le signe `yaw` dans le `smix` !
3. **Manche de roulis à droite :** aileron droit monte, aileron gauche descend.
4. **En mode stabilisé (`ANGLE`) sans toucher aux manches :**
   - Nez vers le bas → les deux volets du V montent pour redresser.
   - Aile droite vers le bas → aileron droit descend, aileron gauche monte.

---

## 3. Réglages spécifiques aux batteries Li-ion (Molicel P42A)

Une cellule Li-ion descend plus bas qu'une LiPo sans dommage, mais ses seuils d'alerte doivent être adaptés pour éviter une coupure en vol :

| Paramètre INAV | Valeur 3S Li-ion | Valeur 4S Li-ion |
|---|---|---|
| `vbat_max_cell_voltage` | 4,22 V | 4,22 V |
| `vbat_warning_cell_voltage` | **3,15 V** (≈ 9,45 V total) | **3,15 V** (≈ 12,60 V total) |
| `vbat_min_cell_voltage` | **2,85 V** (≈ 8,55 V total) | **2,85 V** (≈ 11,40 V total) |
| `battery_capacity` | 4 200 mAh (ou 3 000) | 4 200 mAh |
| `current_meter_scale` | `150` (Matek F405-WING-V2) | `150` |

> [!WARNING]
> En dessous de 3,1 V par cellule en croisière, la tension chute vite : amorce immédiatement le retour au terrain pour atterrir avec ~20 % de réserve (EX-05).

---

## 4. Ports, GPS, Radio et Sécurité au lancer (EX-14, EX-17)

1. **Onglet Ports :**
   - `UART1` : **GPS** (`UBLOX`, 115 200 bauds) + magnétomètre sur I2C (`QMC5883`).
   - `UART2` : **Serial Rx** (protocole `CRSF` pour RadioMaster RP1 ExpressLRS).
   - `UART3` : **VTX** (`IRC Tramp` ou `SmartAudio`, ou `MSP DisplayPort` si Walksnail HD).
2. **Sécurité lancer à la main (hélice propulsive, AMDEC n° 2) :**
   - Activer le mode **`NAV LAUNCH`** (lancement automatique INAV) : le moteur reste **coupé** après armement tant que l'accéléromètre n'a pas détecté la poussée du lancer vers l'avant (et monte progressivement après un court délai configurable `nav_fw_launch_motor_delay ≈ 200 ms`), ce qui garantit que l'hélice ne tourne pas près de la main.
   - Armement obligatoirement sur un **interrupteur dédié 2 positions** (`ARM`), avec pré-armement si souhaité.
3. **Failsafe (EX-14) :**
   - En cas de perte de liaison radio > 1 s : déclencher **`RTH`** (*Return To Home*), altitude minimale de retour `nav_rth_altitude = 60 à 80 m`, orbite d'attente au-dessus du point de départ.
   - Interdire l'armement tant que le GPS n'a pas verrouillé ≥ 8 satellites (`nav_extra_arming_safety = ON`).

---

## 5. Boîte noire (Blackbox) et OSD pour les essais en vol

1. Insérer une carte microSD (FAT32, ≤ 32 Go) dans la Matek F405-WING-V2.
2. Activer le logging **`SDCARD`** à **50–100 Hz** (suffisant pour un avion et peu gourmand en espace) : on y récupérera l'assiette, la vitesse GPS, l'altitude barométrique, la tension, le courant et la puissance électrique pour comparer nos mesures au modèle Python dans [`analyser_log_vol.py`](../06_Essais/analyser_log_vol.py).
3. **Éléments obligatoires sur l'OSD (EX-16) :** tension batterie (totale et par cellule), courant instantané (A) et mAh consommés, altitude barométrique/GPS, vitesse sol (km/h ou m/s), flèche et distance vers le point de départ, mode de vol et qualité de liaison radio (`RQly` / `RSSI dBm`).
