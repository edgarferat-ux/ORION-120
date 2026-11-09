# DOSSIER D'INGÉNIERIE & ÉTUDE AÉRONAUTIQUE — PROJET ORION-120
**Auteur :** Edgar Ferat  
**Formation visée :** École d'Ingénieurs Aéronautique / Mécanique / Systèmes Embarqués  
**Période de réalisation :** Novembre 2026 – En cours  
**Dépôt GitHub public :** [github.com/edgarferat-ux/ORION-120](https://github.com/edgarferat-ux/ORION-120.git)  

---

## 1. Synthèse "Prête à l'Emploi" pour CV & Lettre de Motivation

### Bloc Projet pour CV (Format court & percutant)
> **Projet Ingénierie Drone Voilure Fixe 1,2 m (Projet Personnel ORION-120) — Nov. 2026**
> - **Conception & Dimensionnement :** Rédaction d'un cahier des charges aéronautique (18 exigences chiffrées), analyse de risques AMDEC produit et cycle en V.
> - **Étude Aérodynamique & Simulation :** Dimensionnement analytique sous Python (charge alaire $55.6\text{ g/dm}^2$, polaire parabolique, vitesse de décrochage $9.0\text{ m/s}$). Analyse 2D/3D sous XFLR5 (méthode VLM2) : sélection du profil d'endurance SD7037 ($C_l/C_d \approx 55$), optimisation du vrillage aéro ($-1.5^\circ$) et dimensionnement d'un empennage en V ($423\text{ cm}^2$, dièdre $37^\circ$, marge statique de $14\,\%$).
> - **Structure & CAO :** Modélisation 3D sous SolidWorks pour fabrication additive LW-PLA (allègement de 50 %), intégration d'un longeron traversant en fibre de carbone $\varnothing 8\text{ mm}$ validé à un facteur de charge de rupture de $6\,g$ (+150 % de marge).
> - **Avionique :** Architecture de navigation autonome sous INAV (retour GPS sécurisé, gestion des ruddervators).
> - **Outils & Méthodes :** Python (NumPy, Matplotlib), XFLR5, SolidWorks, Git/GitHub, AMDEC, Cycle en V.

---

## 2. Fiche Projet Détaillée pour Dossier Portfolio & Entretiens d'Admission

### A. Contexte et Problématique
Dans le cadre de ma préparation à l'entrée en école d'ingénieurs, j'ai initié et mené de manière autonome la conception intégrale d'un drone monoplan à voilure fixe de $1.20\text{ m}$ d'envergure.  
L'objectif est de dépasser le simple cadre du modélisme amateur pour **appliquer rigoureusement les méthodes d'ingénierie des bureaux d'études aéronautiques** : justification physique de chaque choix, dimensionnement préliminaire analytique, validation numérique par éléments finis/panneaux tourbillonnaires, conception pour la fabrication additive (DfAM) et gestion des risques.

### B. Cahier des Charges & Exigences Clés (Extraits vérifiables)
- **Envergure ($b$) :** $1.20\text{ m}$ (imposée par compromis portance/transportabilité).
- **Masse maximale au décollage (MTOW) :** $1.10\text{ kg}$ (dont $85\text{ g}$ de marge de masse réservée).
- **Mission opérationnelle :** Observation FPV et vol stabilisé d'une autonomie $\ge 30\text{ min}$ (croisière nominale à $12\text{ m/s}$).
- **Sécurité & Facteur de charge :** Résistance à $n_{lim} = 4\,g$ et $n_{ult} = 6\,g$ sans ruine structurelle.
- **Contrainte de fabrication :** Découpage de l'aile en 3 tronçons pour être imprimable sur plateau standard $220 \times 220 \times 250\text{ mm}$.

---

## 3. Démarche Scientifique & Résultats de l'Étude Aérodynamique

### Étape 1 : Dimensionnement Analytique Préliminaire (Scripts Python automatisés)
J'ai développé une suite de scripts Python (`dimensionnement.py`, `empennage_v.py`, `longeron.py`) articulés autour d'une source unique de vérité (`parametres.py`) permettant de recalculer dynamiquement les performances globales de l'appareil en cas de variation d'hypothèse :
- **Surface alaire ($S$) :** $0.198\text{ m}^2$ ($19.8\text{ dm}^2$).
- **Allongement ($AR$) :** $7.27$ (forme trapézoïdale : corde emplanture $c_r = 200\text{ mm}$, corde saumon $c_t = 130\text{ mm}$, effilement $\lambda = 0.65$).
- **Corde moyenne aérodynamique (CMA) :** $\bar{c} = 167.5\text{ mm}$.
- **Vitesse de décrochage calculée ($V_s$) :** $8.99\text{ m/s}$ ($32.4\text{ km/h}$) pour $C_{L,max} = 1.10$.
- **Finesse maximale estimée de l'avion :** $11.4$ à $10.5\text{ m/s}$.
- **Consommation & Autonomie théorique :** $54\text{ min}$ à $11.7\text{ m/s}$ avec batterie Li-ion 3S 3000 mAh (33.3 Wh à 80 % de décharge utile et 5 W d'avionique).
- **Dimensionnement du longeron en flexion (Tube Carbone pultrudé $\varnothing 8/6\text{ mm}$) :**
  - Moment fléchissant à l'emplanture à $6\,g$ : $M_f = 8.24\text{ N}\cdot\text{m}$.
  - Moment quadratique : $I_z = 137.4\text{ mm}^4$.
  - Contrainte maximale en flexion : $\sigma_{max} = 240\text{ MPa}$ pour une contrainte admissible de $600\text{ MPa}$.
  - **Marge de sécurité : $+150\,\%$** $\rightarrow$ Dimensionnement validé.

### Étape 2 : Analyse 2D Multi-profils sous XFLR5 (XFoil à bas Reynolds)
Une campagne d'analyse comparative a été conduite à $Re = 140\,000$ (Reynolds de croisière) sur 5 profils candidats : *Clark Y*, *SD7037*, *E387*, *MH 32*, et *S7012*.
- **Profil retenu pour la voilure : SD7037**
  - **Finesse 2D :** pic maximal $C_l/C_d \approx 55$ à $C_l = 0.60$.
  - **Facteur d'endurance :** pic de $C_l^{1.5}/C_d$ garantissant la puissance minimale requise en vol palier.
  - **Stabilité de tangage :** $C_{m0} \approx -0.07$ (moment piqueur modéré n'imposant pas de traînée d'équilibrage excessive à l'empennage).
  - **Comportement sain au décrochage :** courbe d'arrondi progressive, absence de perte de portance brutale.
- **Profil retenu pour l'empennage : NACA 0009**
  - Profil symétrique fin (9 % d'épaisseur relative), traînée minimale et réponse linéaire des gouvernes combinées.

### Étape 3 : Simulation 3D Avion Complet (Vortex Lattice Method - VLM2)
Modélisation de l'avion assemblé (aile trapézoïdale avec dièdre et vrillage + empennage en V papillon) :
- **Optimisation du vrillage négatif (wash-out) :** $-1.5^\circ$ appliqué au saumon afin de garantir que l'emplanture décroche systématiquement avant les extrémités d'ailes, conservant ainsi l'autorité en roulis aux ailerons jusqu'aux très basses vitesses.
- **Empennage en V (méthode de Purser & Campbell / NACA Report 823) :**
  - Surface équivalente profondeur : $S_h = 271\text{ cm}^2$ ($V_h = 0.45$).
  - Surface équivalente dérive : $S_v = 151\text{ cm}^2$ ($V_v = 0.035$).
  - Surface développée totale : $S_V = 423\text{ cm}^2$ avec dièdre $\Gamma = 37.0^\circ$ (angle d'ouverture de $106^\circ$).
- **Stabilité Statique & Point Neutre :**
  - Centre de poussée au régime nominal ($\alpha = 3.5^\circ$, $V = 12\text{ m/s}$, $C_L = 0.508$) : $X_{CP} = 92.5\text{ mm}$.
  - Centre de gravité positionné à : $X_{CG} = 65.0\text{ mm}$.
  - Pente de moment de tangage $\frac{dC_m}{d\alpha} < 0$ strictement négative.
  - **Marge statique stabilisée à $\approx 14\,\%$ de la CMA** $\rightarrow$ Stabilité passive robuste aux turbulences atmosphériques.

---

## 4. Architecture Mécanique, CAO & Fabrication Additive

### Conception Assistée par Ordinateur (Dassault Systèmes SolidWorks)
- **Modélisation surfacique et volumique avancée :**
  - Import automatique des profils aérodynamiques sous forme de courbes 3D discrétisées ($X, Y, Z$) issues de XFoil.
  - Lissage volumique multi-sections avec respect rigoureux du vrillage aérodynamique et de l'alignement rectiligne de la ligne de quart avant.
- **Conception pour l'impression 3D (DfAM) :**
  - Découpage par la fonction *Scission* en 3 tronçons verticaux ($\le 200\text{ mm}$) pour compatibilité avec le volume d'impression de $220 \times 220 \times 250\text{ mm}$.
  - Intégration d'un fourreau cylindrique ajusté ($\varnothing 8.2\text{ mm}$) avec tolérance de retrait pour tube carbone $\varnothing 8\text{ mm}$.
  - Pions de centrage anti-torsion ($\varnothing 2\text{ mm}$) aux interfaces de tronçons.
  - Matériau cible : **LW-PLA expansé** (moussage actif à $240^\circ\text{C}$, densité divisée par deux : $\rho \approx 0.45\text{ g/cm}^3$) imprimé en paroi simple ($0.4\text{ mm}$).

---

## 5. Architecture Avionique & Sécurité des Vols

- **Contrôleur de Vol & Firmware :** Choix validé d'**INAV** (comparé à Betaflight et ArduPilot par matrice de décision multicritères) pour sa gestion native des empennages en V (*ruddervators*) et ses algorithmes de navigation sécurisée.
- **Gestion des pannes (Failsafe) :** Retour automatique au point de décollage (*Return to Home* - RTH) et maintien d'altitude autonome par GPS/baromètre en cas de rupture de la liaison radio commande.
- **Maîtrise des risques (AMDEC Produit) :** Identification des modes de défaillance majeurs (sécurité de l'hélice arrière au lancer à la main, risque de centrage arrière, surchauffe du matériau thermoplastique) et mise en place d'actions préventives (mode auto-launch INAV, repères d'équilibrage physiques sur le fuselage).

---

## 6. Glossaire & Notations Techniques Utilisées
- **$C_L$, $C_D$, $C_m$ :** Coefficients adimensionnels de portance, de traînée et de moment de tangage.
- **$Re$ (Nombre de Reynolds) :** Rapport des forces d'inertie sur les forces visqueuses ($Re = \frac{V \cdot c}{\nu}$).
- **CMA ($\bar{c}$) :** Corde Moyenne Aérodynamique.
- **$X_{CG}$ / $X_{NP}$ / Marge Statique :** Position du centre de gravité, du point neutre de l'avion complet, et distance relative définissant le degré de stabilité statique longitudinale.
- **VLM2 (Vortex Lattice Method) :** Méthode de calcul 3D discrétisant les surfaces portantes en panneaux tourbillonnaires.
- **DfAM :** *Design for Additive Manufacturing* (Conception optimisée pour la fabrication additive).
