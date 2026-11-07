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

**Retenu : empennage en V et hélice propulsive.** Point faible à traiter : la sécurité au lancer (voir AMDEC, risque n° 2).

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

| Critère (poids) | LiPo 3S 2200 mAh | **Li-ion 3S 3000 mAh** |
|---|---|---|
| Énergie par gramme (5) | 3 | 5 |
| Courant disponible pour la montée (3) | 5 | 3 |
| Sécurité (3) | 3 | 4 |
| Prix et disponibilité (2) | 5 | 4 |
| **Total** | **49** | **54** |

**Retenu : Li-ion**, la mission étant l'endurance. Il faudra vérifier au banc que le courant maximal du moteur reste dans les limites des cellules.

## 4. Profil d'aile (à compléter en phase 2 avec XFLR5)

Candidats à comparer pour des nombres de Reynolds de 80 000 à 200 000 : **Clark Y**, **SD7037**, **E387**, **MH32**, **S7012**.
Critères : finesse et CL^1,5/CD (endurance) au CL de croisière (≈ 0,6), décrochage progressif, moment de tangage Cm0, épaisseur relative suffisante pour loger le tube de Ø8 mm avec ses parois imprimées (au moins 7 à 8 % pour une corde de 130 mm), facilité d'impression.
