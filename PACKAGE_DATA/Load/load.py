import pandas as pd
import os
from datetime import datetime

def sauvegarder_csv(donnees_vin, nom_fichier="donnees_vin_transformees.csv"):
    """
    Sauvegarde les données de vin transformées en CSV
    """
    try:
        donnees_vin.to_csv(nom_fichier, index=False)
        print(f"Données sauvegardées en CSV: {nom_fichier}")
        print(f"Nombre de lignes sauvegardées: {len(donnees_vin)}")
        return True
    except Exception as e:
        print(f"Erreur lors de la sauvegarde CSV: {e}")
        return False

def sauvegarder_excel(donnees_vin, nom_fichier="donnees_vin_transformees.xlsx"):
    """
    Sauvegarde les données de vin transformées en Excel
    """
    try:
        donnees_vin.to_excel(nom_fichier, index=False)
        print(f"Données sauvegardées en Excel: {nom_fichier}")
        print(f"Nombre de lignes sauvegardées: {len(donnees_vin)}")
        return True
    except Exception as e:
        print(f"Erreur lors de la sauvegarde Excel: {e}")
        return False

def creer_dossier_sortie(dossier="output"):
    """
    Crée le dossier de sortie s'il n'existe pas
    """
    if not os.path.exists(dossier):
        os.makedirs(dossier)
        print(f"Dossier créé: {dossier}")
    return dossier

def sauvegarder_avec_timestamp(donnees_vin, dossier_sortie="output"):
    """
    Sauvegarde les données avec un timestamp dans le nom
    """
    print("Sauvegarde des données transformées...")
    
    # Créer le dossier s'il n'existe pas
    creer_dossier_sortie(dossier_sortie)
    
    # Créer un timestamp pour les noms de fichiers
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Chemins des fichiers avec timestamp
    fichier_csv = os.path.join(dossier_sortie, f"donnees_vin_finales_{timestamp}.csv")
    fichier_excel = os.path.join(dossier_sortie, f"donnees_vin_finales_{timestamp}.xlsx")
    
    # Sauvegarder seulement en CSV 
    resultats = {}
    resultats['csv'] = sauvegarder_csv(donnees_vin, fichier_csv)
    
    # Résumé
    succes = sum(resultats.values())
    print(f"Sauvegarde terminée: {succes}/2 formats réussis")
    
    return resultats

def afficher_resume_donnees(donnees_vin):
    """
    Affiche un résumé des données sauvegardées
    """
    print("\n=== RÉSUMÉ DES DONNÉES FINALES ===")
    print(f"Forme des données: {donnees_vin.shape}")
    print(f"Colonnes: {list(donnees_vin.columns)}")
    print("\nPremières lignes:")
    print(donnees_vin.head())
    
    print("\nTypes des colonnes:")
    print(donnees_vin.dtypes)
    
    # Statistiques pour les colonnes numériques
    colonnes_numeriques = donnees_vin.select_dtypes(include=['float64', 'int64']).columns
    if len(colonnes_numeriques) > 0:
        print(f"\nStatistiques des {len(colonnes_numeriques)} colonnes numériques:")
        print(donnees_vin[colonnes_numeriques].describe())

def sauvegarder_donnees_finales(donnees_vin, dossier_sortie="output"):
    """
    Fonction principale pour sauvegarder les données finales du projet vin
    """
    print("\n=== SAUVEGARDE DES DONNÉES FINALES ===")
    
    # Vérifier que les données ne sont pas vides
    if donnees_vin is None or donnees_vin.empty:
        print("Erreur: Aucune donnée à sauvegarder")
        return False
    
    # Afficher le résumé des données
    afficher_resume_donnees(donnees_vin)
    
    # Sauvegarder avec timestamp
    resultats = sauvegarder_avec_timestamp(donnees_vin, dossier_sortie)
    
    # Message final
    if all(resultats.values()):
        print("Toutes les sauvegardes ont réussi !")
        print(f"Fichiers disponibles dans le dossier: {dossier_sortie}/")
    else:
        print("Certaines sauvegardes ont échoué")
    
    return resultats

# Test de la fonction
if __name__ == "__main__":
    print("Ce fichier sauvegarde les données de vin transformées")
    
    # Test avec des données fictives
    test_data = pd.DataFrame({
        'category': [1, 2, 3, 1, 2],
        'alcohol': [0.8, 0.6, 0.9, 0.7, 0.5],
        'malic_acid': [0.3, 0.5, 0.4, 0.6, 0.2]
    })
    
    print("Test avec des données fictives:")
    sauvegarder_donnees_finales(test_data)