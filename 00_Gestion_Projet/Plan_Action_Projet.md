# Plan d'action & répartition des tâches — ORION-120

| Mise à jour | État global du projet |
|---|---|
| 20/11/2026 | Phases 0, 1 et 2 validées · Phase 3 (CAO SolidWorks) en cours · Dossiers 04, 05, 06 et 07 préparés |

Ce document organise l'ensemble du projet et sépare clairement ce qui est **déjà réalisé**, ce que **tu fais maintenant en modélisation 3D**, et les **prochaines étapes** jusqu'aux essais en vol.

---

## 1. État d'avancement par dossier

| Dossier | Contenu & statut | Prochaine action |
|---|---|---|
| [`00_Gestion_Projet`](../00_Gestion_Projet) | ✅ CDC, planning, budget, AMDEC, comparatif composants/prix, journal de bord à jour | Choisir batterie définitive (3S 4200 ou 4S 4200) et vidéo (analogique / Walksnail) ; saisir les vrais prix à l'achat |
| [`01_Etude_Preliminaire`](../01_Etude_Preliminaire) | ✅ Comparaison à l'existant (`Benchmark_existant.md`) et matrices de décision complètes | Figé (à ajuster seulement si tu changes d'option vidéo/poutre) |
| [`02_Aerodynamique`](../02_Aerodynamique) | ✅ Scripts Python + extraction complète `ORION120_aero.xfl` (`X_NP = 100,3 mm`, centrage `X_CG = 80 mm`, calage `-2,2°`, bilan `CD0 = 0,0333`) | *(Optionnel)* Ajouter polaires 2D Re=180k (SD7037) et 60k (NACA 0009) + analyse dynamique Type 7 dans XFLR5 après la CAO |
| [`03_CAO`](../03_CAO) | 🔄 Courbes XYZ générées, guide et [`Checklist_Modelisation_SolidWorks.md`](../03_CAO/Checklist_Modelisation_SolidWorks.md) prêts | **Ton chantier principal :** modéliser les pièces et l'assemblage dans SolidWorks |
| [`04_Structure`](../04_Structure) | ✅ RDM complète des clés d'ailes imprimées 3D (`Ø14/6 → Ø12/5 → Ø8` PLA+ à plat) + paramètres d'impression | Imprimer et casser 3+1 éprouvettes de flexion pour mesurer la vraie résistance de ton PLA+ |
| [`05_Avionique`](../05_Avionique) | ✅ Schéma de câblage, pinout Matek F405-WING-V2, bilan de puissance (9,8 W), guide INAV | Câbler sur établi (sans hélice) et sauvegarder le dump CLI réel d'INAV dans ce dossier |
| [`06_Essais`](../06_Essais) | ✅ Protocoles d'essais au sol et en vol + script [`analyser_log_vol.py`](../06_Essais/analyser_log_vol.py) prêts | Exécuter les essais au sol (FRR), puis relever les mesures en vol et lancer le script sur les logs |
| [`07_Rapport`](../07_Rapport) | ✅ Plan du rapport et squelette LaTeX [`rapport_ORION120.tex`](../07_Rapport/rapport_ORION120.tex) pré-rempli | Ajouter tes rendus CAO SolidWorks, photos d'essais et mesures en vol au fil de l'avancement |
| [`08_Communication`](../08_Communication) | ✅ Fiche d'ingénierie, CV et portfolio à jour | Produire le poster A3 une fois les rendus SolidWorks et photos du prototype prêts |

---

## 2. Tes tâches immédiates : Modélisation 3D SolidWorks (`03_CAO/`)

Suis l'ordre de [`Checklist_Modelisation_SolidWorks.md`](../03_CAO/Checklist_Modelisation_SolidWorks.md) :
1. **Clés d'ailes (`ORION120_Cles_Ailes.SLDPRT`) :** tubes Ø 14/6, Ø 12/5 et Ø 8 avec méplat de 1 mm dessous (impression à plat) + pions arrière anti-rotation.
2. **Demi-aile et 3 tronçons (`ORION120_Aile_Troncon1/2/3.SLDPRT`) :** lissage SD7037 (`200 → 130 mm`, recul `17,5 mm`, vrillage `-1,5°`), logements de clés avec jeu `+0,3 mm` et fourreau interne `1,2 mm`, découpe aileron (`y = 410 → 590 mm`, une seule pièce) et logement servo ES3352 sur T3 (T2 reste lisse, câble servo traversant `y = 400` et `y = 200`), scission à `200` et `400 mm`.
3. **Empennage en V (`ORION120_Empennage_V.SLDPRT`) :** lissage NACA 0009 (`130 → 80 mm`, `250 mm` développés le long du panneau, soit 525 cm² au total), dièdre `37°`, calage `-2,2°`, gouvernes `30 %` de corde.
4. **Fuselage pod + poutre (`ORION120_Fuselage_Pod.SLDPRT`) :** trappe batterie `21700` (pack en faisceau triangle ≈ 44 × 40 × 75 mm dans le pod 60 × 65 mm), platine Matek `54×36 mm`, caméra avant, dégagement hélice `9"` (`R = 115 mm`), poignée de lancer loin de l'hélice.
5. **Assemblage général (`ORION120_Assemblage_General.SLDASM`) :** vérifier que **X<sub>CG</sub> = 80 ± 3 mm** sous *Propriétés de masse*.

---

## 3. Ce qui suivra après ta modélisation 3D (Séquence jusqu'au vol)

1. **Tests d'impression & éprouvettes (Phase 4) :** imprimer 1 tronçon test LW-PLA + 4 éprouvettes PLA+, valider le jeu des clés et mesurer la contrainte de rupture réelle.
2. **Revue CDR :** figer la CAO si l'assemblage confirme X<sub>CG</sub> = 80 mm et la masse visée ; imprimer l'avion complet.
3. **Banc moteur & avionique (Phase 5) :** souder la Matek F405-WING-V2, tester la poussée statique (≥ 0,6 × poids), charger l'aile assemblée à 4 g puis 6 g, valider la portée ELRS et le failsafe `RTH` sans hélice.
4. **Revue FRR → Premier vol (Phase 6) :** test de plané, premier vol à vue au club FFAM, puis mesure d'autonomie en vol FPV avec export Blackbox INAV.
5. **Valorisation (Phase 7) :** compiler le rapport PDF final dans Overleaf et exporter des rendus SolidWorks + photos pour le poster A3 et le portfolio.
