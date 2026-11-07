"""Lance tous les calculs de dimensionnement d'ORION-120."""
import dimensionnement
import empennage_v
import longeron

if __name__ == "__main__":
    dimensionnement.main()
    empennage_v.main()
    longeron.main()
