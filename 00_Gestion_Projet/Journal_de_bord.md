# Journal de bord — ORION-120

Une entrée par séance de travail : ce qui a été fait, les décisions prises **et pourquoi**, les problèmes rencontrés. En entretien, c'est la preuve que tu as vraiment mené le projet.

| Date | Phase | Travail réalisé | Décision / justification | Prochaine étape |
|---|---|---|---|---|
| 07/11/2026 | 0 | Création de la structure du projet, cahier des charges v0.1, premier dimensionnement | Empennage en V + hélice propulsive pour la caméra FPV ; INAV plutôt que Betaflight (empennage en V géré nativement, retour au départ GPS) ; corde d'emplanture de 200 mm pour tenir sur un plateau de 220 mm | Installer Python, Git et XFLR5 ; comparer des avions existants |
| 08/11/2026 | 1 & 2 | Analyse comparative 2D (Re=140k) et modélisation 3D sous XFLR5 (VLM2) | Profil SD7037 retenu (finesse 2D max 64,5 ; 55,4 en croisière), vrillage -1,5°, NACA 0009 pour le V (dièdre 37°) | Export XFLR5 et génération courbes SolidWorks |
| 09/11/2026 | 2 & 3 | Synthèse aéro, tutoriel débutant SolidWorks, dossier technique JSON | Figeage du découpage en 3 tronçons pour plateau 220 mm | Début modélisation SolidWorks |
| 19/11/2026 | 3 & 4 | Benchmark composants/prix, architecture avionique, décision structurale | Choix Matek F405-WING-V2, M10Q-5883, RP1, EMAX ES3352 ; décision d'Edgar de remplacer les tubes carbone d'aile par des tubes imprimés 3D ; étude batterie P42A | Vérification RDM complète des tubes imprimés 3D |
| 20/11/2026 | 2–7 | Extraction exacte `ORION120_aero.xfl`, RDM tubes imprimés, bilan CD0, config INAV, protocoles d'essais et LaTeX | Correction centrage ($X_{NP}=100,3\text{ mm} \rightarrow X_{CG}=80\text{ mm}$ pour MS = 12 % selon EX-11) et calage V (-2,2°) ; tubes PLA+ imprimés à plat $\varnothing 14/6 \to 12/5 \to 8\text{ mm}$ (marge +42 % à 6 g) ; avionique recalculée à 10 W | Modélisation 3D SolidWorks par Edgar (`Checklist_Modelisation_SolidWorks.md`) |
