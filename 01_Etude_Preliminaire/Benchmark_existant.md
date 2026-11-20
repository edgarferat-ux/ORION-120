# Comparaison avec l'existant (Benchmark) — ORION-120

Avant de figer la géométrie d'ORION-120, les caractéristiques cibles ont été comparées à des drones / motoplaneurs FPV du marché de taille similaire (~1,0 à 1,5 m d'envergure), en mousse EPP/EPO ou imprimés en 3D (LW-PLA).

> [!NOTE]
> Les valeurs de référence des appareils commerciaux ci-dessous proviennent des fiches constructeurs publiques (ordres de grandeur de conception) ; seules les données d'ORION-120 proviennent des calculs et simulations de ce dépôt.

| Modèle de référence | Envergure | Masse en vol | Surface / Charge alaire | Architecture & Matériau | Enseignement pour ORION-120 |
|---|---|---|---|---|---|
| **ZOHD Drift** *(réf. endurance légère)* | 0,88 m | ~320–400 g | ~11,5 dm² (~32 g/dm²) | Monoplan propulsif, empennage en T, EPP | Très léger mais peu rigide ; montre l'efficacité de la configuration pod + poutre + propulsif pour la caméra FPV |
| **Volantex Ranger / Phoenix 1,6 m** *(réf. observation)* | 1,60 m | ~1 100–1 400 g | ~29 dm² (~45 g/dm²) | Monoplan propulsif, fuselage plastique/EPO | Allongement élevé (~8,8) idéal pour l'autonomie, mais trop encombrant pour un plateau d'impression 220 mm |
| **Eclipson Model C / A** *(réf. imprimé LW-PLA)* | 1,00–1,20 m | ~550–900 g | ~17–21 dm² (~35–45 g/dm²) | Monoplan LW-PLA paroi simple | Démontre la viabilité du LW-PLA sans supports à 1 périmètre, mais manque de volume interne pour gros pack Li-ion |
| **Mini Talon** *(réf. V-tail FPV)* | 1,30 m | ~1 400–2 000 g | ~30 dm² (~55–65 g/dm²) | Aile haute, **empennage en V**, propulsif, EPO | Référence de stabilité et d'emport FPV ; valide la charge alaire ~55 g/dm² et l'intérêt du V-tail en vol d'endurance |
| **ORION-120 (ce projet)** | **1,20 m** | **1,06–1,12 kg** | **19,8 dm² (54–56 g/dm²)** | **Monoplan SD7037, V-tail NACA 0009, propulsif, LW-PLA + clés PLA+** | Compromis entre l'encombrement d'un 1,2 m démontable en 3 tronçons et la capacité d'emport Li-ion + INAV |

## Synthèse de positionnement

1. **Charge alaire (54–56 g/dm²) :** intermédiaire entre un planeur pur (~35 g/dm²) et un porteur FPV lourd (~65 g/dm²). Assure un décrochage modéré ($V_s \approx 9,0\text{ m/s}$, facilement lançable à la main) tout en résistant au vent en croisière (12–15 m/s).
2. **Allongement ($AR = 7,27$) :** légèrement inférieur à un planeur 1,6 m ($AR \approx 9$), imposé par la corde d'emplanture de 200 mm nécessaire pour tenir sur un plateau $220\text{ mm}$ tout en conservant une épaisseur suffisante pour loger les clés d'ailes imprimées 3D ($\varnothing 14/6\text{ mm}$).
3. **Configuration empennage en V + propulsif :** reprise des porteurs FPV éprouvés (type Mini Talon), avec deux gouvernes seulement et une caméra avant totalement dégagée.
