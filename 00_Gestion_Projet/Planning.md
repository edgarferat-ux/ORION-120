# Planning — ORION-120

Le projet est découpé en phases fermées par des **revues**, comme dans l'industrie aéronautique. On ne passe à la phase suivante que si la revue est validée.

| Revue | Signification | Statut | Ce qu'on valide |
|---|---|---|---|
| SRR | Revue des exigences | ✅ Validée (07/11) | Le cahier des charges est complet et chiffré |
| PDR | Revue de conception préliminaire | ✅ Validée (09/11, mise à jour 20/11) | L'architecture, l'étude aéro XFLR5 et la RDM sont justifiées |
| CDR | Revue de conception détaillée | 🔄 En cours (CAO Edgar) | La CAO SolidWorks, le centrage et la liste d'achat sont figés |
| FRR | Revue d'aptitude au vol | ⏳ À venir | Les essais au sol sont réussis et la check-list est prête |

```mermaid
gantt
    title ORION-120 — Planning prévisionnel
    dateFormat YYYY-MM-DD
    axisFormat %b %y
    section 0. Cadrage
    Cahier des charges, budget, risques   :a1, 2026-11-07, 14d
    Revue SRR                             :milestone, m1, after a1, 0d
    section 1. Étude préliminaire
    Comparaison avec l'existant           :b1, after a1, 7d
    Dimensionnement Python                :b2, after a1, 14d
    Matrices de décision                  :b3, after b1, 7d
    Revue PDR                             :milestone, m2, 2026-12-12, 0d
    section 2. Aéro détaillée
    Choix du profil (XFLR5, analyse 2D)   :c1, 2026-12-12, 14d
    Aile et avion complet (XFLR5, VLM)    :c2, after c1, 14d
    Stabilité statique et dynamique       :c3, after c2, 10d
    section 3. CAO et structure
    CAO aile, fuselage, empennage         :d1, 2027-01-10, 30d
    Calculs de structure                  :d2, 2027-01-20, 15d
    Revue CDR                             :milestone, m3, 2027-02-14, 0d
    section 4. Fabrication
    Éprouvettes et réglages d'impression  :e1, 2027-02-01, 14d
    Impression et assemblage              :e2, 2027-02-15, 30d
    section 5. Intégration et essais au sol
    Câblage et configuration INAV         :f1, 2027-03-10, 14d
    Banc de poussée, essai de chargement de l'aile, centrage :f2, after f1, 10d
    Revue FRR                             :milestone, m4, 2027-04-05, 0d
    section 6. Essais en vol
    Premier vol et réglages               :g1, 2027-04-06, 21d
    Mesure des performances               :g2, after g1, 30d
    section 7. Valorisation
    Rapport technique                     :h1, 2027-05-01, 45d
    Poster et portfolio                   :h2, 2027-06-01, 15d
```

> Ce planning est tenu à jour : chaque écart est noté dans le [journal de bord](Journal_de_bord.md).
