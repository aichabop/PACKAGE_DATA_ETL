"""
Pipeline ETL complet pour les données de vin
"""

from datetime import datetime
import pandas as pd

# Importer nos 3 modules depuis leurs dossiers
from Extraction.extraction import extraction_des_donnees
from Transformation.Transfo import transformer_donnees_vin
from Load.load import sauvegarder_donnees_finales

def executer_pipeline_vin_complet(dossier_sortie="output"):
    """
    Exécute le pipeline ETL complet pour les données de vin
    
    Paramètres:
    - dossier_sortie: dossier où sauvegarder les résultats finaux
    
    Retourne:
    - Dictionnaire avec le statut et les résultats
    """
    
    print("=" * 60)
    print("PIPELINE ETL - DONNÉES DE VIN")
    print("=" * 60)
    print(f"Début d'exécution: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # ===== ÉTAPE 1: EXTRACT =====
        print("\n[1/3] EXTRACT - Récupération des données...")
        print("-" * 40)
        
        donnees_brutes = extraction_des_donnees()
        
        if donnees_brutes is None:
            raise Exception("Impossible de récupérer les données")
        
        print(f"Extraction réussie: {donnees_brutes.shape}")
        
        # ===== ÉTAPE 2: TRANSFORM =====
        print("\n[2/3] TRANSFORM - Transformation des données...")
        print("-" * 40)
        
        donnees_transformees = transformer_donnees_vin(donnees_brutes)
        
        if donnees_transformees is None or donnees_transformees.empty:
            raise Exception("Erreur lors de la transformation")
        
        print(f"Transformation réussie: {donnees_transformees.shape}")
        
        # ===== ÉTAPE 3: LOAD =====
        print("\n[3/3] LOAD - Sauvegarde des données...")
        print("-" * 40)
        
        resultats_sauvegarde = sauvegarder_donnees_finales(donnees_transformees, dossier_sortie)
        
        # ===== RÉSUMÉ FINAL =====
        print("\n" + "=" * 60)
        print("PIPELINE TERMINÉ AVEC SUCCÈS")
        print("=" * 60)
        print(f"Données traitées: {len(donnees_brutes)} lignes")
        print(f"Données finales: {len(donnees_transformees)} lignes")
        print(f"Colonnes finales: {len(donnees_transformees.columns)}")
        print(f"Fichiers sauvegardés dans: {dossier_sortie}/")
        print(f"Fin d'exécution: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        return {
            'statut': 'succès',
            'donnees_finales': donnees_transformees,
            'nb_lignes_traitees': len(donnees_brutes),
            'nb_lignes_finales': len(donnees_transformees),
            'colonnes_finales': list(donnees_transformees.columns),
            'sauvegarde': resultats_sauvegarde
        }
        
    except Exception as e:
        print(f"\nERREUR DANS LE PIPELINE: {e}")
        print("=" * 60)
        return {
            'statut': 'erreur',
            'erreur': str(e)
        }

def executer_pipeline_simple():
    """
    Version simple pour lancer rapidement le pipeline
    """
    return executer_pipeline_vin_complet()

def main():
    """
    Point d'entrée principal du script
    """
    print("Lancement du pipeline ETL pour les données de vin...")
    
    # Exécuter le pipeline complet
    resultat = executer_pipeline_simple()
    
    # Afficher le résultat final
    if resultat['statut'] == 'succès':
        print("\nPipeline exécuté avec succès!")
        print(f"Vous pouvez maintenant utiliser vos données nettoyées dans le dossier 'output/'")
    else:
        print(f"\nPipeline échoué: {resultat['erreur']}")
        print("Vérifiez les messages d'erreur ci-dessus")

# ========== EXÉCUTION ==========
if __name__ == "__main__":
    main()