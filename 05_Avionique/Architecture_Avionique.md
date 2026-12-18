# Architecture et Intégration Avionique — ORION-120

| Version | Date | Auteur | Statut |
|---|---|---|---|
| 0.1 | 19/11/2026 | Edgar Ferat | Spécification issue du benchmark composants |

Ce document synthétise l'architecture électrique, le schéma synoptique de câblage, le plan d'adressage des ports (UART/I2C/PWM) et le bilan de puissance électrique de bord.

---

## 1. Choix du Cœur Avionique : Matek F405-WING-V2

Le contrôleur de vol retenu est la **Matek Systems F405-WING-V2**, sous firmware **INAV** (target : `MATEKF405SE`).

### Caractéristiques clés pour ORION-120 :
- **Tension d'entrée :** 9 V à 30 V (compatible direct pack Li-ion 3S ou 4S).
- **Distribution de puissance intégrée (PDB) & Shunt de courant :** capteur 220 A pour télémétrie mAh consommés en temps réel dans l'OSD.
- **Régulateurs de tension embarqués (BEC dédiés) :**
  - **BEC Vx (5 V / 6 V / 7,2 V - 5 A continu) :** dédié exclusivement à l'alimentation des 4 servomoteurs (évite tout risque de "brownout" / chute de tension sur le microcontrôleur lors d'efforts aérodynamiques violents).
  - **BEC 5 V (2 A) :** contrôleur de vol, récepteur radio ExpressLRS, GPS.
  - **BEC 9 V / 12 V (2 A) :** émetteur vidéo (VTX) et caméra FPV.
- **Microcontrôleur & Capteurs :** STM32F405 (168 MHz), gyroscope/accéléromètre ICM42688-P, baromètre de précision DPS310, lecteur de carte MicroSD (Blackbox haute fréquence).

---

## 2. Synoptique Global de Câblage Électrique

```mermaid
flowchart TD
    subgraph ALIMENTATION["1. Source Énergie"]
        BATT["Batterie Li-ion 3S / 4S (Molicel P42A)<br/>Connecteur XT60"]
    end

    subgraph PDB_FC["2. Contrôleur de Vol : Matek F405-WING-V2"]
        CURRENT["Capteur de courant & PDB"]
        MCU["STM32F405 (INAV)"]
        OSD["Puce OSD Vidéo"]
        BEC_SERVO["BEC Vx réglable (6V - 5A)"]
        BEC_5V["BEC 5V (2A)"]
        BEC_9V["BEC 9V/12V (2A)"]
    end

    subgraph PROPULSION["3. Chaîne de Propulsion"]
        ESC["ESC 40A-50A BLHeli_S"]
        MOTOR["Moteur Brushless 2814 900KV<br/>(Hélice propulsive repliable 9x6)"]
    end

    subgraph COMMANDES["4. Servomoteurs (Empennage V & Ailerons)"]
        S1["Servo 1 : Aileron Gauche (ES3352)"]
        S2["Servo 2 : Aileron Droit (ES3352)"]
        S3["Servo 3 : Ruddervator Gauche (EMAX ES3352)"]
        S4["Servo 4 : Ruddervator Droit (EMAX ES3352)"]
    end

    subgraph RADIO_NAV["5. Liaison Radio & Navigation GPS"]
        ELRS["Récepteur RadioMaster RP1 (ExpressLRS 2.4GHz)"]
        GPS["Module GNSS Matek M10Q-5883<br/>(GPS + Boussole QMC5883L)"]
    end

    subgraph FPV_SYSTEM["6. Chaîne Vidéo FPV"]
        CAM["Caméra FPV (Avant du pod)"]
        VTX["Émetteur Vidéo VTX (Analogique 1W ou Walksnail HD)"]
        ANT["Antenne FPV accordée"]
    end

    %% Connexions d'énergie
    BATT -->|"Ligne principale (VBat)"| CURRENT
    CURRENT --> ESC
    ESC -->|"Triphasé"| MOTOR
    CURRENT --> BEC_SERVO
    CURRENT --> BEC_5V
    CURRENT --> BEC_9V

    %% Alimentations régulées
    BEC_SERVO -->|"Rail 6V dédié"| S1
    BEC_SERVO -->|"Rail 6V dédié"| S2
    BEC_SERVO -->|"Rail 6V dédié"| S3
    BEC_SERVO -->|"Rail 6V dédié"| S4
    BEC_5V -->|"5V propre"| MCU
    BEC_5V -->|"5V propre"| ELRS
    BEC_5V -->|"5V propre"| GPS
    BEC_9V -->|"9V/12V filtré"| VTX
    BEC_9V -->|"9V/12V filtré"| CAM

    %% Signaux logiques et bus
    MCU -->|"PWM S1"| ESC
    MCU -->|"PWM S2"| S1
    MCU -->|"PWM S3"| S2
    MCU -->|"PWM S4"| S3
    MCU -->|"PWM S5"| S4
    ELRS -->|"Bus CRSF (UART2 Tx/Rx)"| MCU
    GPS -->|"Protocole UBLOX (UART1 Tx/Rx)"| MCU
    GPS -->|"Bus I2C (SDA / SCL) Boussole"| MCU
    
    %% Flux vidéo et OSD
    CAM -->|"Vidéo In (Cam)"| OSD
    OSD -->|"Vidéo Out (avec incrustation télémétrie)"| VTX
    VTX --> ANT
    MCU -.->|"Contrôle SmartAudio / IRC Tramp (UART3 Tx)"| VTX
```

---

## 3. Plan d'Adressage des Ports (Pinout / Mapping INAV)

| Périphérique | Type de Port | Pins FC (Matek F405-WING) | Protocole / Rôle |
|---|---|---|---|
| **GPS (Position, vitesse, altitude)** | UART 1 | TX1 / RX1 | `UBLOX` (Baudrate 115 200, refresh 10 Hz) |
| **Boussole / Magnétomètre** | Bus I2C 1 | DA1 / CL1 | Bus I2C boussole externe (cap magnétique précis) |
| **Récepteur ExpressLRS (RP1)** | UART 2 | TX2 / RX2 | Protocole série `CRSF` (ultra-faible latence + télémétrie) |
| **Télémétrie / Contrôle VTX** | UART 3 | TX3 | `SmartAudio` ou `IRC Tramp` (changement fréquence/puissance via radio) |
| **Port libre (Télémétrie modem / ESP32)**| UART 4 / 6 | TX4/RX4, TX6/RX6 | Disponible pour liaison longue portée MAVLink future |
| **Moteur (ESC)** | Sortie PWM | `S1` | Signal moteur (DShot300 ou PWM standard 50-400 Hz) |
| **Aileron Gauche** | Sortie PWM | `S2` | Servo aileron gauche (Mixer INAV) |
| **Aileron Droit** | Sortie PWM | `S3` | Servo aileron droit |
| **Ruddervator Gauche (V-Tail)** | Sortie PWM | `S4` | Servomoteur gouverne gauche en V |
| **Ruddervator Droit (V-Tail)** | Sortie PWM | `S5` | Servomoteur gouverne droite en V |

---

## 4. Bilan de Puissance Électrique de Bord

Hypothèse de tension nominale : pack Li-ion 3S (11,1 V) ou 4S (14,8 V).

| Sous-système | Tension nominale | Consommation max (Pointe) | Consommation moyenne (Croisière) | Source alimentation |
|---|---|---|---|---|
| **Contrôleur de vol F405** | 5 V | 0,25 A (1,25 W) | 0,15 A (0,75 W) | BEC 5V interne |
| **Récepteur ELRS RP1** | 5 V | 0,10 A (0,50 W) | 0,08 A (0,40 W) | BEC 5V interne |
| **GPS + Compass M10Q** | 5 V | 0,10 A (0,50 W) | 0,06 A (0,30 W) | BEC 5V interne |
| **4x Servos (dont 2 EMAX ES3352)** | 6 V | 2,50 A (15,0 W - manœuvre brusque) | 0,40 A (2,40 W - vol stabilisé) | **BEC Vx 6V (5A)** |
| **Caméra FPV** | 9 V | 0,15 A (1,35 W) | 0,12 A (1,08 W) | BEC 9V interne |
| **VTX (Émetteur 800-1000 mW)** | 9 V | 0,80 A (7,20 W) | 0,55 A (4,95 W) | BEC 9V interne |
| **Moteur 2814 (Croisière 12 m/s)** | VBat (11,1 V - 14,8 V) | ~25 A à 30 A (Plein gaz montée) | **~2,0 A à 2,5 A (~25 W à 30 W)** | Ligne directe batterie |
| **Total Puissance Avionique (hors moteur)** | — | **~25 W** | **~9,8 W** | — |

> [!NOTE]
> En vol de croisière stabilisé, la consommation avionique totale reste inférieure à **10 W**, ce qui correspond parfaitement à notre marge de calcul prise en compte dans les scripts aérodynamiques.

---

## 5. Règles d'Implantation Physique & Réduction des Bruits Électromagnétiques (CEM)

Pour fiabiliser la réception des signaux faibles (GPS et radio) et éviter les parasites sur la vidéo :
1. **Séparation spatiale :**
   - **GPS / Magnétomètre :** monté sur le dessus du fuselage ou sur une aile, le plus loin possible du moteur brushless et des câbles de puissance (minimum 10 cm) pour éviter de fausser la boussole.
   - **Émetteur vidéo (VTX) :** placé à l'arrière ou sur un côté, éloigné de l'antenne radio ExpressLRS de 2,4 GHz pour éviter l'intermodulation.
2. **Filtrage de puissance :**
   - Ajout d'un condensateur Low-ESR (35 V – 470 µF à 1 000 µF) soudé directement sur les pads de batterie de la carte Matek afin d'absorber les pics de tension inductifs générés par l'ESC lors des variations de gaz.
3. **Sécurité Failsafe (RTH) :**
   - INAV est paramétré pour déclencher la procédure `RTH` (Return-To-Home) automatique après 1 seconde de coupure radio : montée automatique à 80 m d'altitude de sécurité, retour en ligne droite vers les coordonnées de décollage enregistrées, puis circuit d'attente circulaire (*loiter*) au-dessus du pilote.
