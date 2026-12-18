# Composants, caractéristiques et prix — ORION-120

| Version | Date | Statut |
|---|---|---|
| 0.1 | 19/11/2026 | Recherche web, **prix indicatifs non vérifiés chez les revendeurs** |

> [!WARNING]
> Les prix et masses ci-dessous viennent de recherches web (résumés de fiches vendeurs). Ils sont en dollars, tels que trouvés, et varient avec le revendeur, les taxes et les frais de port. Vérifie chaque ligne sur la fiche produit avant d'acheter. Les lignes marquées *(estimation)* n'ont pas été retrouvées dans les recherches.

## 1. Effet d'une batterie plus grosse sur ORION-120

Calcul : [`scenarios_batterie.py`](../02_Aerodynamique/scripts/scenarios_batterie.py), à partir du bilan de masse actualisé (905 g hors batterie, avec clés d'ailes imprimées 3D sans carbone et avionique 10 W, CD0 = 0,035, rendement propulsion = 0,456).

| Batterie (Li-ion Molicel P42A) | Énergie | Masse avion | Décrochage | Autonomie théorique | Tube PLA+ Ø14/6 (marge) | Verdict |
|---|---|---|---|---|---|---|
| Référence 3S1P 3000 mAh | 33 Wh | 1 065 g | 8,8 m/s | ≈ 48 min | +47 % | OK (marge 35 g sous 1 100 g) |
| 3S1P 4200 mAh | 47 Wh | 1 120 g | 9,1 m/s | ≈ 63 min | +40 % | Dépasse 1 100 g de 20 g (tolérance CDR) |
| 4S1P 4200 mAh | 62 Wh | 1 210 g | 9,4 m/s | ≈ 78 min | +30 % | Nécessite tolérance EX-03 ≤ 1 250 g |
| 3S2P 8400 mAh | 93 Wh | 1 355 g | 10,0 m/s | ≈ 103 min | +16 % | Limite décrochage 10 m/s |
| 4S2P 8400 mAh | 124 Wh | 1 490 g | 10,4 m/s | ≈ 122 min | +5 % | Hors EX-03 **et** EX-08 |

Les scénarios 4S et 3S2P incluent +20 g pour un moteur 2814 et un contrôleur 40 A.

**Ce qu'il faut retenir**
- La masse maximale compatible avec un décrochage ≤ 10 m/s (EX-08) est **1 360 g**. Au-delà de 1 100 g, il faut modifier l'exigence EX-03 dans le cahier des charges, ce qui est une décision de conception à tracer dans le journal de bord.
- Le **3S1P 4200 mAh** est le meilleur premier pas : +40 % d'énergie pour +55 g, sans toucher au cahier des charges.
- Les autonomies sont **théoriques et optimistes** : elles ignorent la chute de tension des cellules, le rendement réel de l'hélice et l'incertitude sur CD0. Ne les cite pas comme résultats avant les essais en vol.
- Plus de masse veut aussi dire : poussée de lancer à la main ≥ 0,6 × poids (EX-10) à revérifier, et un nouveau calcul de centrage dans XFLR5 (la batterie est la plus grosse masse mobile).
- L'avion dépassait déjà 800 g : l'obligation de signalement électronique (EX-18) ne change pas avec une batterie plus grosse.

## 2. Composants par fonction

### Motorisation

| Composant | Caractéristiques | Prix indicatif | Remarque |
|---|---|---|---|
| **SunnySky X2814 900 KV** (recommandé si batterie ≥ 4S ou masse > 1,1 kg) | Poussée ≈ 1,5 à 1,8 kg selon hélice et tension | 35 à 45 USD | Réputé pour l'endurance, bon rapport qualité/prix |
| T-Motor AT2814 | Poussée ≈ 1,6 à 2 kg | 55 à 75 USD | Meilleur rendement, plus cher |
| Surpass/Hobbywing 2814 880 KV | Poussée ≈ 1,4 à 1,6 kg | 20 à 30 USD | Option économique |
| Moteur 2212 | Pour avions de 500 à 800 g | — | La recherche le juge trop petit à 1,1 kg avec batterie lourde (chauffe, rendement). Acceptable seulement en configuration de référence 3S, à vérifier au banc de poussée |
| Contrôleur moteur 40 à 50 A *(estimation)* | BLHeli_S ou équivalent, avec BEC séparé si besoin | 20 à 30 USD *(estimation)* | La carte de vol Matek fournit déjà 5 V pour l'électronique |
| Hélice repliable 9 à 10", pas 4,5 à 6 | Repliable = survie à l'atterrissage sur le ventre avec hélice propulsive | 10 à 15 USD *(estimation)* | À tester au banc (poussée, courant) |

KV conseillé : **850 à 900 KV pour 4S ou 3S2P**, environ 1 100 KV si on reste strictement en 3S.

### Contrôleur de vol (INAV)

**Matek F405-WING-V2** : 40 à 50 USD, 25 g.
- Processeur STM32F405, gyroscope ICM42688-P, baromètre DPS310, OSD intégré (puce AT7456E), lecteur microSD pour la boîte noire.
- Entrée 9 à 30 V (3S à 6S), capteur de courant 220 A intégré, 10 sorties PWM, 6 UART.
- Régulateurs intégrés : 5 V (2 A) pour l'électronique, 9/12 V (2 A) pour la vidéo, et une sortie **5 / 6 / 7,2 V à 5 A pour les servos**, utile avec les 4 servos du V.
- Compatible 3S comme 4S : pas de contrainte pour l'évolution de batterie.

### GPS et boussole

| Composant | Masse | Prix indicatif | Remarque |
|---|---|---|---|
| **Matek M10Q-5883** (GPS + boussole) | 8 g | 25 à 34 USD | À préférer : INAV a besoin d'une boussole pour le retour au départ fiable |
| BetaFPV GPS M10 | 2,5 à 3,2 g | 15 à 22 USD | Léger et peu cher, vérifier la présence d'une boussole avant achat |

### Radio

**RadioMaster RP1** (récepteur ExpressLRS 2,4 GHz) : 2,2 g, 15 à 19 USD. Il faut un émetteur compatible ExpressLRS (non chiffré ici).

### Servos pour le V (4 gouvernes de profondeur/dérive : 2 servos, plus 2 si ailerons)

| Composant | Masse | Couple | Prix indicatif | Remarque |
|---|---|---|---|---|
| **EMAX ES3352** (numérique, 2 roulements) | 12,4 g | 2,4 kg·cm (4,8 V), 2,8 kg·cm (6 V) | 12 à 18 USD | Mince (9,2 mm) : bon pour l'empennage. Mieux centré, donc moins de dérive de trim |
| Servo 9 g métal générique | 9 à 13 g | 1,8 à 2,2 kg·cm | 3 à 6 USD | Économique, mais jeu et dérive du centre à la longue, gênants sur un V où chaque panneau fait tangage et lacet |

### Vidéo FPV

| Option | Masse (caméra + émetteur) | Prix du matériel embarqué | Prix avec lunettes ou écran | Remarque |
|---|---|---|---|---|
| **Analogique** | 8 à 20 g | 45 à 100 USD | 150 à 400 USD | Le plus léger, dégradation progressive, image moyenne. Utilise l'OSD de la Matek |
| **Walksnail Avatar** | 24 à 26 g | 130 à 170 USD | 450 à 600 USD | HD, bien supporté par INAV, plus léger que DJI |
| DJI O4 Air Unit | 32 à 40 g | 220 à 290 USD | 900 USD et plus | HD, plus cher et plus encombrant, écosystème fermé |

Choix raisonnable pour commencer : **analogique** si le budget est serré, **Walksnail** si tu veux la HD. À trancher dans la matrice de décision.

### Batterie

| Pack | Masse | Prix indicatif | Remarque |
|---|---|---|---|
| Cellule Molicel P42A 21700 | 65 à 68 g | 4 à 7 USD la cellule | 4,2 Ah, 3,6 V nominal, 30 à 45 A max |
| Pack 3S1P 4200 mAh | 210 à 225 g | 15 à 22 USD si assemblé soi-même, 35 à 50 USD tout fait | Premier pas conseillé |
| Pack 4S1P 4200 mAh | 275 à 295 g | à calculer (4 cellules + câblage) | Nécessite un moteur 2814 |
| Pack 4S2P 8400 mAh | 550 à 580 g | à calculer | Hors cahier des charges actuel |

Pour un pack Li-ion, il faut régler INAV avec des seuils adaptés (environ 2,8 à 3,0 V par cellule sous charge, pas les 3,5 V d'une LiPo). Le soudage par points de cellules est un risque d'incendie : n'assemble un pack toi-même que si tu sais le faire, sinon achète-le tout fait. Garde le sac de sécurité (AMDEC, risque n° 4).

## 3. Budget électronique indicatif (hors structure imprimée)

Hypothèse : moteur 2814, contrôleur 40 A, hélice, 2 à 4 servos EMAX, Matek F405-WING, GPS M10Q-5883, RP1, batterie 3S1P 4200 mAh en pack tout fait.

| Poste | Bas | Haut |
|---|---|---|
| Motorisation (moteur, contrôleur, hélice) | 65 USD | 105 USD |
| Servos (2 à 4 EMAX) | 24 USD | 72 USD |
| Contrôleur de vol | 40 USD | 50 USD |
| GPS avec boussole | 25 USD | 34 USD |
| Récepteur | 15 USD | 19 USD |
| Vidéo (analogique ou Walksnail) | 45 USD | 170 USD |
| Batterie 3S1P 4200 mAh | 35 USD | 50 USD |
| **Total électronique** | **≈ 250 USD** | **≈ 500 USD** |

À ajouter : structure (LW-PLA, PLA+ pour clés d'ailes, visserie, voir [Budget.md](Budget.md)), émetteur radio compatible ExpressLRS, chargeur, lunettes ou écran FPV. Le budget de 500 € du cahier des charges (hors imprimante et radio) est tenable avec l'option analogique, serré avec le Walksnail.

## 4. Actions proposées

1. Décider d'une batterie : rester à 1 100 g avec le **3S 4200 mAh**, ou relever EX-03 (jusqu'à 1 360 g maximum pour garder Vs ≤ 10 m/s).
2. Choisir le type de vidéo (analogique ou Walksnail) dans [Matrice_decision.md](../01_Etude_Preliminaire/Matrice_decision.md).
3. Mettre à jour [Budget.md](Budget.md) avec les vrais prix une fois les revendeurs choisis.
4. Si la masse change, relancer `run_all.py` et refaire le centrage dans XFLR5.
