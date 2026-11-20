"""Lance tous les calculs de dimensionnement, d'aérodynamique et de structure d'ORION-120."""
import dimensionnement
import empennage_v
import extraire_xflr5
import longeron
import scenarios_batterie
import trainee_parasite

if __name__ == "__main__":
    dimensionnement.main()
    trainee_parasite.main()
    empennage_v.main()
    longeron.main()
    scenarios_batterie.main()
    extraire_xflr5.main()
