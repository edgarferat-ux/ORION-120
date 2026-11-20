# Cahier des charges fonctionnel — ORION-120

| Version | Date | Auteur | Modification |
|---|---|---|---|
| 0.1 | 07/11/2026 | E. Ferat | Création |
| 0.2 | 20/11/2026 | E. Ferat | Ajout option batterie 4200 mAh (EX-03) et structure d'aile 100 % imprimée 3D (EX-04) |

## 1. Contexte et mission

Drone d'observation FPV à voilure fixe, de conception personnelle, imprimé en 3D. Mission type : décollage lancé à la main, montée à 50–100 m, vol d'observation de **30 min minimum** avec retour vidéo en temps réel, retour et atterrissage sur le ventre.

## 2. Exigences

Chaque exigence est **chiffrée** et **vérifiable**. La dernière colonne indique comment on prouvera qu'elle est respectée (A = analyse, I = inspection, E = essai).

### Exigences de conception

| ID | Exigence | Valeur | Priorité | Vérification |
|---|---|---|---|---|
| EX-01 | Envergure | 1,20 m ± 10 mm | Obligatoire | I |
| EX-02 | Configuration | Monoplan, empennage en V, hélice propulsive | Obligatoire | I |
| EX-03 | Masse max au décollage | ≤ 1 100 g *(tolérance ≤ 1 200 g si pack 4S 4200 mAh retenu en CDR)* | Obligatoire | I (pesée) |
| EX-04 | Fabrication | ≥ 90 % de la masse de structure imprimée en 3D (FDM), clés d'ailes imprimées 3D sans carbone | Obligatoire | I |
| EX-06 | Taille des pièces | Chaque pièce imprimable sur un plateau de 220 × 220 × 250 mm | Obligatoire | I |
| EX-07 | Transport | Démontable (ailes et empennage), plus grande pièce ≤ 650 mm | Souhaité | I |

### Exigences de performance

| ID | Exigence | Valeur | Priorité | Vérification |
|---|---|---|---|---|
| EX-05 | Autonomie | ≥ 30 min (objectif 45 min) avec 20 % de réserve batterie | Obligatoire | A puis E |
| EX-08 | Vitesse de décrochage | ≤ 10 m/s | Obligatoire | A puis E |
| EX-09 | Vitesse de croisière | 12 à 15 m/s | Souhaité | E (journal de vol) |
| EX-10 | Lancer à la main | Poussée statique ≥ 0,6 × poids | Obligatoire | E (banc de poussée) |
| EX-11 | Stabilité | Marge statique entre 8 et 15 % de la CMA ; modes dynamiques stables ou lents | Obligatoire | A (XFLR5) puis E |
| EX-12 | Structure | Facteur de charge limite de 4 g, extrême de 6 g, sans rupture | Obligatoire | A puis E (essai de chargement de l'aile) |

### Exigences avionique et sécurité

| ID | Exigence | Valeur | Priorité | Vérification |
|---|---|---|---|---|
| EX-13 | Contrôleur de vol | INAV, modes manuel, stabilisé et retour au départ | Obligatoire | E |
| EX-14 | Comportement en cas de perte de liaison radio | Retour automatique au point de départ par GPS | Obligatoire | E (au sol puis en vol) |
| EX-15 | Liaison radio | ≥ 1 km (ExpressLRS) | Souhaité | E |
| EX-16 | Retour vidéo FPV | Caméra avant, affichage à l'écran : tension batterie, altitude, vitesse, direction du point de départ | Obligatoire | E |
| EX-17 | Sécurité au lancer | Hélice hors de portée de la main du lanceur ; moteur armé uniquement par interrupteur | Obligatoire | I |
| EX-18 | Réglementation | Conformité aux règles DGAC (enregistrement, formation, signalement électronique si masse ≥ 800 g) | Obligatoire | I |

## 3. Contraintes

- **Budget :** ≤ 500 € hors imprimante et radiocommande (voir [Budget.md](Budget.md)).
- **Délai :** premier vol avant fin avril 2027 ; rapport final en juin 2027.
- **Matériaux :** le LW-PLA ramollit vers 55–60 °C, donc il ne faut jamais laisser l'avion en plein soleil ou dans une voiture.

## 4. Hors périmètre (version 1)

Vol entièrement autonome par points de passage, train d'atterrissage, volets. Ce sont des pistes pour une version 2.
