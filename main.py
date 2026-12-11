from utils import DatasetExplorer


def main():

    # Créer l'objet
    explorer = DatasetExplorer()

    # Charger les données
    df = explorer.charger_donnees()

    # Informations générales
    explorer.informations()

    # Statistiques descriptives
    print(explorer.statistiques())

    # Valeurs manquantes
    print(explorer.gerer_valeurs_manquantes())

    # Nettoyage
    df_clean = explorer.preparer_donnees()

    # Regroupement par qualité de taille
    resultat = explorer.grouper(
        colonnes="cut",
        variable="price",
        methode="mean"
    )

    print(resultat)

if __name__=="__main__":
    main()
