# DOSSIER D'INGÉNIERIE & ÉTUDE AÉRONAUTIQUE — PROJET ORION-120
**Auteur :** Edgar Ferat  
**Formation visée :** École d'Ingénieurs Aéronautique / Mécanique / Systèmes Embarqués  
**Période de réalisation :** Novembre 2026 – En cours  
**Dépôt GitHub public :** [github.com/edgarferat-ux/ORION-120](https://github.com/edgarferat-ux/ORION-120.git)  

---

## 1. Synthèse courte (pour CV / candidatures)

> **Projet Ingénierie Drone Voilure Fixe 1,2 m (ORION-120) — 2026–2027**
> - **Conception & Gestion :** Cahier des charges aéronautique (18 exigences chiffrées), matrices de décision, AMDEC et pilotage par revues (SRR, PDR, CDR).
> - **Étude Aérodynamique :** Dimensionnement analytique Python (charge alaire 55,6 g/dm², bilan traînée C<sub>D0</sub>=0,0333, décrochage 9,0 m/s). Analyse 2D/3D sous XFLR5 (XFoil/VLM2) : sélection du profil SD7037 (C<sub>l</sub>/C<sub>d</sub> = 55,4 en croisière, max 64,5), vrillage -1,5°, empennage en V (525 cm² retenus pour 423 cm² minimum calculés, dièdre 37°), extraction du point neutre (X<sub>NP</sub>=100,3 mm) et recalibrage du centrage à X<sub>CG</sub>=80 mm (marge statique 12,0 %).
> - **Structure RDM & CAO SolidWorks :** Conception 100 % imprimable en 3D (LW-PLA 3 tronçons pour plateau 220 mm) avec tubes d'ailes imprimés à plat en PLA+ (Ø 14/6 → Ø 12/5 → Ø 8 mm), validés en flexion à 6 g (marge +42 % à +292 %).
> - **Avionique :** Matek F405-WING-V2 sous INAV, GPS+boussole M10Q-5883 (failsafe RTH), ExpressLRS, servos digitaux EMAX ES3352 et protocole d'essais Blackbox.

---

## 2. Fiche Projet Détaillée (Portfolio & Entretiens)

### A. Contexte et Démarche
Projet personnel visant à concevoir, simuler, fabriquer et instrumenter en vol un drone monoplan FPV d'endurance (≥ 30 min) de 1,20 m d'envergure en suivant la méthodologie d'un bureau d'études (Cycle en V, source unique de paramètres Python, traçabilité des décisions dans un journal de bord).

### B. Résultats de l'Étude Aérodynamique (Python + XFLR5 v6.62)
1. **Géométrie & Performances (1,10 kg, avionique 10 W) :**
   - Surface alaire S = 0,198 m², allongement AR = 7,27, effilement λ = 0,65, CMA c̄ = 167,5 mm.
   - Vitesse de décrochage V<sub>s</sub> = 8,99 m/s, finesse maximale estimée 11,4, autonomie théorique estimée à 46 min (pack 3S 3000 mAh) ou 62 min (pack 3S 4200 mAh Molicel P42A, à vérifier en vol).
   - Bilan analytique de traînée parasite (`trainee_parasite.py`) : C<sub>D0</sub> = 0,0333 (marge conservatrice 0,035 retenue).
2. **Sélection des profils sous XFLR5 (Re = 140 000, N<sub>crit</sub> = 9) :**
   - Comparatif de 4 profils sur les données réelles d'`ORION120_aero.xfl` : **SD7037** (C<sub>l</sub>/C<sub>d</sub> = 55,4 en croisière à C<sub>l</sub>=0,64, max 64,5, C<sub>L,max</sub> = 1,260 doux), face au MH 32 (54,4 / C<sub>L,max</sub>=1,144), Clark Y (47,8) et E387 (43,0 en croisière à cause d'un bulbe laminaire). Empennage : **NACA 0009** symétrique.
3. **Simulation 3D VLM2 & Recalibrage du centrage :**
   - Croisière à 12 m/s (1,10 kg) : C<sub>L,crois</sub> = 0,618 atteint à α = 4,74°.
   - Pente longitudinale dC<sub>m</sub>/dC<sub>L</sub> = -0,2110 → Point neutre exact **X<sub>NP</sub> = 100,3 mm**.
   - Correction par rapport au test initial (65 mm donnait 21,1 %, trop piqueur) : centrage fixé à **X<sub>CG</sub> = 80 mm** donnant une **marge statique de 12,0 %** (cœur de la plage EX-11 : 8–15 %) et calage de l'empennage en V à -2,2°.
   - Vrillage de -1,5° au saumon validé : la portance locale culmine à y = ± 123 mm, garantissant un décrochage à l'emplanture avant les ailerons.

### C. Structure RDM & Conception pour Impression 3D (Sans carbone dans les ailes)
- Voilure en **LW-PLA** scindée en 3 tronçons par demi-aile (≤ 200 mm, compatible plateau 220 × 220 mm).
- Assemblage assuré par **tubes d'ailes imprimés à plat en PLA+** (avec méplat inférieur anti-rotation, évitant le délaminage inter-couches) logés dans l'épaisseur du SD7037 (18,4 mm à l'emplanture) :
  - Emplanture (y=0, M = 8,24 N·m à 6 g) : Ø 14/6 mm → σ = 31,7 MPa (**marge +42 %** face à 45 MPa adm.).
  - Jonction y=200 mm : Ø 12/5 mm → σ = 19,0 MPa (**marge +137 %**).
  - Jonction y=400 mm : Ø 8 mm plein → σ = 11,5 MPa (**marge +292 %**).
  - Flèche théorique en bout d'aile (tubes seuls) : 18,4 mm à 1 g et 110,2 mm à 6 g ; masse totale des clés (2 ailes) : 119,4 g.

### D. Avionique & Validation Expérimentale Prévue
- **Électronique :** Matek F405-WING-V2 (3 rails BEC séparés, courant 220 A, microSD Blackbox), GPS+boussole M10Q-5883, récepteur ELRS RP1, servos digitaux EMAX ES3352 sur le V, mode `NAV LAUNCH` sécurisé pour hélice propulsive.
- **Essais préparés (`06_Essais/`) :** caractérisation sur éprouvettes imprimées (à plat vs debout), essai statique de voilure à 4 g et 6 g, banc de poussée statique et script Python d'exploitation des logs Blackbox INAV.
