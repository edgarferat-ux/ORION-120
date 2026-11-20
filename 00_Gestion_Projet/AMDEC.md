# AMDEC et analyse des risques — ORION-120

Cotations de 1 à 5. **G** = gravité, **O** = probabilité d'apparition, **D** = difficulté de détection (5 = très difficile à détecter). **C = G × O × D**. On traite en priorité les risques dont C ≥ 40.

## A. AMDEC produit (modes de défaillance de l'avion)

| # | Élément | Défaillance | Effet | Cause | G | O | D | C | Action | C après |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Liaison radio | Perte du signal | Perte de contrôle, crash ou vol hors zone | Distance, obstacle, antenne mal orientée | 5 | 3 | 3 | **45** | Retour au départ INAV par GPS, test de portée au sol, antennes en V | 15 |
| 2 | Lancer à la main | Main du lanceur touchée par l'hélice | Blessure | Hélice propulsive à l'arrière | 5 | 2 | 4 | **40** | Position de l'hélice et point de prise étudiés en CAO, lancement moteur au ralenti ou mode de lancement automatique INAV | 10 |
| 3 | Centrage | Centre de gravité trop en arrière | Avion instable, crash au premier vol | Batterie mal placée, mauvaise estimation des masses | 5 | 3 | 2 | 30 | Point neutre calculé avec XFLR5 ($X_{NP}=100,3\text{ mm}$), repère à $X_{CG}=80\text{ mm}$ sur l'aile, vérification avant chaque vol | 10 |
| 4 | Batterie | Emballement thermique (incendie) | Incendie | Choc, surcharge, décharge trop profonde | 5 | 1 | 4 | 20 | Sac de sécurité, alarme de tension basse (2,85–3,15 V/cell. Li-ion), inspection après chaque choc | 10 |
| 5 | Clés d'ailes et aile imprimées | Rupture ou délaminage en vol | Crash | Anisotropie FDM (impression verticale), flèche excessive ou matage du LW-PLA | 5 | 2 | 4 | **40** | Impression **à plat** en PLA+ avec méplat anti-rotation, fourreau interne 1,2 mm, essais sur éprouvettes + essai statique à 6 g | 12 |
| 6 | Empennage en V et poutre | Flottement ou rupture à l'atterrissage | Perte d'empennage | Panneaux trop souples, jeu dans les tringles, poutre sous-dimensionnée | 4 | 2 | 4 | 32 | Tringles sans jeu, servos digitaux pignons métal, poutre $\varnothing 24/20\text{ mm}$ imprimée (ou carbone) | 12 |
| 7 | LW-PLA et clés PLA+ | Déformation thermique | Avion vrillé ou clé ramollie | Chaleur (soleil, voiture $> 55^\circ\text{C}$) | 3 | 3 | 2 | 18 | Couleur claire, rangement à l'ombre, contrôle du vrillage avant vol | 6 |
| 8 | Servo | Blocage d'une gouverne | Perte de contrôle | Surcharge, pignon cassé | 4 | 2 | 3 | 24 | Pignons métal, essai des gouvernes avant chaque vol | 12 |
| 9 | GPS | Position fausse | Retour au départ raté | Mauvaise réception, interférences | 4 | 2 | 3 | 24 | GPS éloigné de l'émetteur vidéo, au moins 8 satellites avant d'armer | 8 |

## B. Risques projet

| Risque | Probabilité | Impact | Plan d'action |
|---|---|---|---|
| Crash au premier vol | Élevée | Élevé | Fichiers d'impression prêts pour réimprimer vite, pièces de rechange, aide d'un pilote expérimenté en club |
| Retard d'impression | Moyenne | Moyen | Imprimer d'abord les pièces les plus critiques, marge de 2 semaines dans le planning |
| Dépassement de masse | Élevée | Élevé | Bilan de masse tenu à jour, pesée de chaque pièce, marge de 85 g |
| Dépassement de budget | Moyenne | Moyen | Suivi prévu/réel, matériel réutilisable |
| Manque de temps (cours) | Moyenne | Élevé | Périmètre de la version 1 réduit au minimum, fonctions avancées en version 2 |
