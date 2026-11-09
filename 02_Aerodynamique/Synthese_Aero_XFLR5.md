# Note de Synthèse Aérodynamique — Validation Phase 2 (PDR)
**Projet :** ORION-120  
**Auteur :** Edgar Ferat  
**Date de validation :** 09/11/2026  
**Outil de simulation :** XFLR5 v6.62 (XFoil 2D & VLM2 3D)  
**Fichiers associés :**  
- Projet XFLR5 : [`02_Aerodynamique/xflr5/ORION120_aero.xfl`](../xflr5/ORION120_aero.xfl)  
- Export nominal : [`02_Aerodynamique/xflr5/OpPoint_3.5deg.txt`](../xflr5/OpPoint_3.5deg.txt)  

---

## 1. Synthèse du Choix des Profils

### Aile Principale : SD7037-092-88
L'analyse comparative 2D menée à $Re = 140\,000$ (régime de croisière) entre le *Clark Y*, l'*E387*, le *MH 32* et le *SD7037* a conduit à retenir le **SD7037** :
- **Finesse 2D maximale :** pic de $C_l/C_d \approx 55$ centré sur $C_l \approx 0.60$.
- **Facteur d'endurance :** pic de $C_l^{1.5}/C_d$ le plus étendu de l'échantillon, garantissant la consommation minimale requise pour dépasser 30 minutes de vol.
- **Comportement au décrochage :** progressif et sans hystérésis brutale de bulbe de décollement à ce régime.
- **Intégrabilité structurelle :** épaisseur relative de 9.2 % permettant d'implanter le fourreau et le tube carbone $\varnothing 8\,\text{mm}$ jusqu'au saumon ($e_{saumon} = 0.092 \times 130 = 12.0\,\text{mm} > 8\,\text{mm}$).

### Empennage en V : NACA 0009
- Profil biconvexe symétrique fin (9 % d'épaisseur relative).
- Traînée parasite nulle à portance nulle et comportement linéaire des gouvernes combinées profondeur/dérive.

---

## 2. Résultats de Simulation 3D Avion Complet (VLM2)

### Conditions de Vol de Référence
- **Vitesse nominale :** $V_\infty = 12.0\,\text{m/s}$ ($43.2\,\text{km/h}$)
- **Masse totale modélisée :** $m = 1.100\,\text{kg}$ ($W = 10.79\,\text{N}$)
- **Surface alaire de référence :** $S = 0.198\,\text{m}^2$ ($19.8\,\text{dm}^2$)
- **Corde moyenne aérodynamique (CMA) :** $\bar{c} = 167.5\,\text{mm}$

### Point de Fonctionnement Nominal ($\alpha = 3.5^\circ$)
| Paramètre Aérodynamique | Valeur Calculée | Interprétation / Conformité |
|---|---|---|
| **Portance globale ($C_L$)** | **0.508** | Équilibre la masse de 1.10 kg à 12 m/s ($L = \frac{1}{2} \rho S V^2 C_L \approx 10.8\,\text{N}$) |
| **Traînée induite ($C_{Di}$)** | **0.01097** | Très faible, excellent rendement de forme ($\lambda = 0.65$) |
| **Moment de tangage ($C_m$)** | **-0.084** | Moment piqueur modéré et facilement compensable |
| **Centre de poussée ($X_{CP}$)** | **92.5 mm** | Derrière le bord d'attaque de l'aile |
| **Position du centre de gravité ($X_{CG}$)** | **65.0 mm** | Fixé par bilan de masse à l'intérieur du pod avant |
| **Marge statique ($MS$)** | **$\approx 14\,\%$ de la CMA** | Conforme au domaine de vol stable ($8\,\% \le MS \le 15\,\%$) |

### Stabilité Statique Longitudinale
La dérivée $\frac{dC_m}{d\alpha}$ est strictement négative sur toute la plage utile ($0^\circ$ à $10^\circ$). L'avion est **naturellement stable en tangage**, ce qui garantit une excellente tolérance aux rafales et simplifie l'asservissement sous le contrôleur de vol INAV.

---

## 3. Données Géométriques Figées pour la CAO

Toutes les cotes ci-dessous constituent la référence absolue pour la conception des pièces dans **SolidWorks** :

### Aile Principale
- **Demi-envergure :** $600\,\text{mm}$ (Envergure totale : $1\,200\,\text{mm}$)
- **Corde d'emplanture ($c_r$) :** $200\,\text{mm}$ (Profil SD7037)
- **Corde de saumon ($c_t$) :** $130\,\text{mm}$ (Profil SD7037)
- **Flèche au bord d'attaque :** recul de $17.5\,\text{mm}$ au saumon afin d'avoir une ligne à 25 % de corde **strictement rectiligne** pour le longeron carbone $\varnothing 8\,\text{mm}$.
- **Position du longeron :** axe situé à $50.0\,\text{mm}$ en arrière du bord d'attaque sur toute l'envergure.
- **Vrillage aérodynamique (wash-out) :** $-1.5^\circ$ (bord d'attaque incliné vers le bas) au saumon pour éviter le départ en vrille en décrochage.
- **Découpage en tronçons :** 3 tronçons par demi-aile ($\approx 200\,\text{mm}$ par tronçon) pour compatibilité plateau d'impression $220 \times 220\,\text{mm}$.

### Empennage en V
- **Profil :** NACA 0009
- **Angle de dièdre ($\Gamma$) :** $37.0^\circ$ par rapport au plan horizontal (angle d'ouverture entre les panneaux de $106^\circ$).
- **Corde à l'emplanture :** $130\,\text{mm}$
- **Corde au sommet :** $80\,\text{mm}$
- **Longueur d'un panneau :** $250\,\text{mm}$ (projetée latérale)
- **Bras de levier :** $550\,\text{mm}$ entre le quart avant de l'aile et la base de l'empennage.
- **Gouvernes :** ruddervators sur 30 % de la corde (corde mobile de $39\,\text{mm}$ à la base et $24\,\text{mm}$ au saumon).
