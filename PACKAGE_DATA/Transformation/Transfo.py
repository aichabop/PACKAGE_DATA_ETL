import pandas as pd


class ValeurManquante:
    """
    Cette classe permet de calculer le nombre de valeurs manquantes
    """
    @staticmethod
    def calcul_valeur_manquante(df: pd.DataFrame):
        """
        La fonction calcule le nombre de valeur manquante 
        ---L'argument ----
        Le DataFrame à analyser df: (pd.DataFrame) 
        ---return---
        il retourne le nombre de valeur manquantes (res)
        """ 
        if not isinstance(df, pd.DataFrame):
            raise TypeError("df doit être un DataFrame pandas")
                   
        if df.empty:
            return pd.DataFrame()
          
        res = df.isnull().sum()
        return res

class Nombre_Doublons:
    @staticmethod
    def calcul_doublons(df: pd.DataFrame):
        """
        Calcule le nombre de doublons dans un DataFrame. 
        Arguments :
            df (pandas.DataFrame) : Le DataFrame à analyser. 
        Retourne :
            int : Le nombre total de lignes dupliquées.
        """
        if not isinstance(df, pd.DataFrame):
            raise TypeError("df doit être un DataFrame pandas")
         
        if df.empty:
            return pd.DataFrame()
         
        res = int(df.duplicated().sum())
        return res

class Imputation:
    @staticmethod
    def imputer_par_moyenne(df: pd.DataFrame):
        """
        Impute les valeurs manquantes d'une colonne en les remplaçant par la moyenne. 
        Arguments :
            df (pandas.DataFrame) : Le DataFrame à analyser.
            colonne (str) : La colonne à imputer. 
        Retourne :
            pandas.DataFrame : Le DataFrame avec la colonne imputée.
        """
        if not isinstance(df, pd.DataFrame):
            raise TypeError("df doit être un DataFrame pandas")
                 
        if df.empty:
            return pd.DataFrame()
                 
        df_copy = df.copy()
        df_copy = df_copy.fillna(df_copy.mean(numeric_only=True))
        return df_copy
          
    @staticmethod
    def imputer_par_mediane(df: pd.DataFrame):
        """
        Impute les valeurs manquantes d'une colonne en les remplaçant par la médiane. 
        Arguments :
            df (pandas.DataFrame) : Le DataFrame à analyser.
            colonne (str) : La colonne à imputer. 
        Retourne :
            pandas.DataFrame : Le DataFrame avec la colonne imputée.
        """
        if not isinstance(df, pd.DataFrame):
            raise TypeError("df doit être un DataFrame pandas")
                 
        if df.empty:
            return pd.DataFrame()
        
        df_copy = df.copy()
        df_copy = df_copy.fillna(df_copy.median(numeric_only=True))
        return df_copy
          
    @staticmethod
    def imputer_mode(df: pd.DataFrame):
        """
        Impute les valeurs manquantes d'un DataFrame en utilisant le mode (valeur la plus fréquente). 
        Arguments :
            df (pandas.DataFrame) : Le DataFrame à analyser. 
        Retourne :
            pandas.DataFrame : Le DataFrame avec les valeurs manquantes remplacées par le mode.
        """
        if not isinstance(df, pd.DataFrame):
            raise TypeError("df doit être un DataFrame pandas")
         
        if df.empty:
            return pd.DataFrame()
         
        return df.fillna(df.mode().iloc[0])

class DataFrameUtils:
    @staticmethod
    def renommer_colonnes(df: pd.DataFrame, nouveau_nom_colonnes: dict) -> pd.DataFrame:
        df_copy = df.copy()
        df_copy.rename(columns=nouveau_nom_colonnes, inplace=True)
        return df_copy
       
    @staticmethod
    def convertir_plusieurs_en_categorie(df, col, typee):
        """
        Convertit plusieurs colonnes en type catégoriel.
             
        Args:
            df (pd.DataFrame): Le DataFrame contenant les données.
            columns (list): Liste des colonnes à convertir.
                 
        Returns:
            pd.DataFrame: Le DataFrame avec les colonnes converties.
        """
        df_copy = df.copy()
        df_copy[col] = df_copy[col].astype(typee)
        return df_copy
         
    @staticmethod
    def normaliser_donnees(df: pd.DataFrame, column: str):
        df_copy = df.copy()
        df_copy[column] = (df_copy[column] - df_copy[column].min()) / (df_copy[column].max() - df_copy[column].min())
        return df_copy

class Normalisation:
   @staticmethod
   def detecter_anomalies(df: pd.DataFrame, threshold: float = 3.0) -> pd.DataFrame:
        """
        Détecte les anomalies dans un DataFrame en utilisant la méthode du Z-Score. 
        Args:
            df (pd.DataFrame): Le DataFrame à analyser.
            threshold (float): Le seuil de Z-Score pour considérer une valeur comme une anomalie. 
        Returns:
            pd.DataFrame: Un DataFrame contenant les lignes considérées comme des anomalies.
        """           
        z_scores = (df - df.mean()) / df.std()
        anomalies = df[(z_scores.abs() > threshold).any(axis=1)]
        if anomalies.empty:
            return "Aucune anomalie détectée."
        return anomalies

# ========== FONCTION PRINCIPALE DE TRANSFORMATION ==========

def transformer_donnees_vin(wine_data):
    """
    Transforme les données exactement comme dans votre notebook
    """
    print("Début de la transformation...")
    
    # 1. ANALYSER LES DONNÉES 
    print("Analyse des données...")
    vm = ValeurManquante()
    valeurs_manquantes = vm.calcul_valeur_manquante(wine_data)
    print("Valeurs manquantes par colonne:")
    print(valeurs_manquantes)
    
    nd = Nombre_Doublons()
    nb_doublons = nd.calcul_doublons(wine_data)
    print(f"Nombre de doublons: {nb_doublons}")
    
    # 2. IMPUTATION 
    print("Imputation des données...")
    imp = Imputation()
    wine_data = imp.imputer_par_moyenne(wine_data)
    
    # 3. DÉTECTION ANOMALIES 
    print("Détection des anomalies...")
    norm = Normalisation()
    anomalies = norm.detecter_anomalies(wine_data)
    print(f"Anomalies détectées:")
    print(anomalies)
    
    # 4. RENOMMER LES COLONNES 
    print("Renommage des colonnes...")
    wine_cols = [
        "class", "alcohol", "malic_acid", "ash", "alcalinity_of_ash", "magnesium",
        "total_phenols", "flavanoids", "nonflavanoid_phenols", "proanthocyanins",
        "color_intensity", "hue", "od280_od315_of_diluted_wines", "proline"
    ]
    
    rename_dict = {i: name for i, name in enumerate(wine_cols)}
    wine_data = DataFrameUtils.renommer_colonnes(wine_data, rename_dict)
    print("Colonnes renommées")
    
    # 5. TRANSFORMER class → category 
    print("Transformation class → category...")
    wine_data.rename(columns={"class": "category"}, inplace=True)
    wine_data = DataFrameUtils.convertir_plusieurs_en_categorie(wine_data, col="category", typee="int")
    print("Transformation terminée")
    
    # 6. NORMALISER LES DONNÉES 
    print("Normalisation des données...")
    colonnes_numeriques = wine_data.select_dtypes(include=['float64', 'int64']).columns
    colonnes_a_normaliser = [col for col in colonnes_numeriques if col != 'category']
    
    for col in colonnes_a_normaliser:
        wine_data = DataFrameUtils.normaliser_donnees(wine_data, col)
        print(f"Colonne '{col}' normalisée")
    
    print(f"Transformation terminée! Forme finale: {wine_data.shape}")
    print("Premières lignes:")
    print(wine_data.head())
    
    return wine_data

# Test de la fonction
if __name__ == "__main__":
    print("Ce fichier transforme les données de vin avec vos vraies classes")