import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_recettes_path = os.path.join(BASE_DIR, 'model_recettes.pkl')
model_depenses_path = os.path.join(BASE_DIR, 'model_depenses.pkl')
commune_encoder_path = os.path.join(BASE_DIR, 'commune_encoder.pkl')

def predire_budget(commune, annee):
    try:
        # Charger les modèles à la demande
        model_recettes = joblib.load(model_recettes_path)
        model_depenses = joblib.load(model_depenses_path)
        encoder = joblib.load(commune_encoder_path)
    except FileNotFoundError as e:
        return {"error": f"Fichier modèle introuvable: {str(e)}"}

    # Convertir la commune en majuscules pour la comparaison
    commune_upper = commune.upper()
    
    # Convertir toutes les communes de l'encodeur en majuscules pour la comparaison
    communes_upper = [c.upper() for c in encoder.classes_]
    
    # Trouver la commune correspondante (insensible à la casse)
    try:
        index = communes_upper.index(commune_upper)
        commune_exacte = encoder.classes_[index]  # Utiliser le nom exact de la commune
    except ValueError:
        return {"error": f"Commune inconnue: {commune}. Communes disponibles: {', '.join(encoder.classes_)}"}

    commune_encoded = encoder.transform([commune_exacte])[0]
    X_input = np.array([[annee, commune_encoded]])

    try:
        recettes = model_recettes.predict(X_input)[0]
        depenses = model_depenses.predict(X_input)[0]
    except Exception as e:
        return {"error": f"Erreur lors de la prédiction: {str(e)}"}

    return {
        "recettes": round(recettes, 2),
        "depenses": round(depenses, 2)
    }
