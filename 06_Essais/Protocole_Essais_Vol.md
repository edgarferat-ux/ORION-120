# Protocole d'essais en vol — ORION-120

| Version | Date | Auteur | Statut |
|---|---|---|---|
| 0.1 | 20/11/2026 | Edgar Ferat | Protocole de préparation (phase 6) |

Objectif : valider en conditions réelles les exigences de vol (**EX-05, EX-08, EX-09, EX-11, EX-13, EX-14, EX-15, EX-16**) et **confronter les courbes théoriques aux mesures en vol** grâce aux enregistrements Blackbox d'INAV.

---

## 1. Conditions du premier vol (Maiden Flight)

- **Lieu :** terrain dégagé d'un club d'aéromodélisme (FFAM), avec présence d'un pilote expérimenté pour le lancer et les premiers trimmages à vue (*LOS* — sans lunettes FPV au premier vol).
- **Météo :** vent ≤ 10–15 km/h (3–4 m/s), laminaire, pas de pluie, pas d'exposition prolongée de l'avion en LW-PLA au soleil fort avant le vol.
- **Réglementation (EX-18) :** numéro d'exploitant UAS apposé sur le fuselage, balise de signalement électronique activée si masse ≥ 800 g, vol à vue directe (< 120 m sol).

---

## 2. Check-list avant chaque vol

- [ ] Structure intacte : aucune fissure aux collages ni jeu dans les tringles des gouvernes.
- [ ] Ailes verrouillées : clés d'ailes engagées à fond, verrouillage mécanique (vis nylon / clip) serré.
- [ ] **Centrage vérifié** aux repères physiques sous l'aile (**$X_{CG} = 80\text{ mm} \pm 3\text{ mm}$** du bord d'attaque d'emplanture).
- [ ] Batterie chargée et sanglée solidement (ne doit pas bouger au lancer).
- [ ] Sens de débattement des gouvernes vérifié en modes `MANUAL` **et** `ANGLE`.
- [ ] GPS verrouillé ($\ge 8$ satellites), point `HOME` enregistré.
- [ ] Test de coupure radio à courte distance au sol (vérification de la réponse `RTH` sur les gouvernes sans hélice ou moteur désarmé).

---

## 3. Programme progressif des essais en vol

### Vol 1 — Plané sans moteur puis vol à vue (`MANUAL` / `ANGLE`)
1. **Essai de plané (moteur coupé) :** lancer droit face au vent au-dessus d'herbe haute. Observer la trajectoire :
   - Piqué brutal → centrage trop avant ou calage empennage insuffisamment négatif.
   - Cabré + décrochage immédiat → centrage trop arrière (**NE PAS VOLER AU MOTEUR**, avancer la batterie).
2. **Premier vol motorisé à vue (5 min) :** monter à ~60 m en mode `ANGLE`, puis ajuster les trims pour tenir le palier sans action sur les manches vers 12–13 m/s.
3. Atterrissage moteur coupé face au vent, contrôle immédiat de la température moteur/ESC et des collages.

### Vol 2 — Caractérisation des vitesses et validation sécurité
1. **Décrochage en altitude (> 80 m, EX-08) :** réduire progressivement les gaz en palier, noter la vitesse minimale avant abattée (comparer avec $V_s = 9,0\text{ m/s}$ prévu). Vérifier que l'aile s'enfonce droit sans partir en vrille brutale (validation du vrillage $-1,5^\circ$).
2. **Validation RTH (EX-14) :** à 80–100 m de distance face au vent, activer le mode `RTH` par interrupteur et vérifier que l'avion revient spontanément vers le point de départ et orbite.

### Vol 3 — Vol de performance et comparaison théorie / mesure (EX-05, EX-09)
1. Effectuer 3 paliers stabilisés d'au moins 60 s chacun dans deux sens opposés (aller-retour pour annuler l'effet du vent) à différentes vitesses air estimées (≈ 10, 12, 14, 16 m/s).
2. Extraire le fichier CSV de la carte microSD (Blackbox INAV) et le traiter avec [`analyser_log_vol.py`](analyser_log_vol.py).
3. Remplir le tableau de bilan ci-dessous pour le rapport technique :

| Grandeur | Prévu (Python / XFLR5) | Mesuré en vol | Écart (%) | Explication physique |
|---|---|---|---|---|
| Vitesse de décrochage $V_s$ | 9,0 m/s | | | |
| Puissance électrique en palier à 12 m/s | ≈ 36 W (avec 10 W avionique) | | | |
| Taux de chute plané (finesse réelle $L/D$) | ≈ 11,4 (finesse max) | | | |
| Autonomie extrapolée (à 80 % batterie) | ≈ 45 min (3S 3000) / ≈ 63 min (3S 4200) | | | |
| Incidence de croisière à 12 m/s | ≈ 4,7° (VLM2) | | | |
