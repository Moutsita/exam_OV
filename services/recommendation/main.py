from fastapi import FastAPI
import joblib # Pour charger le modèle ML plus tard
import os

app = FastAPI(title="Service Recommandation - DIT")

@app.get("/recommendations/{user_id}")
def get_reco(user_id: int):
    # Pour l'instant, on simule une réponse
    # Plus tard, le modèle ML (model.pkl) fera le travail [cite: 81]
    return {
        "user_id": user_id,
        "recommendations": ["Livre IA 1", "Livre Big Data 2"]
    }

@app.post("/train")
def train_model():
    # Cet endpoint sera utilisé par DVC pour lancer l'entraînement [cite: 83, 95]
    return {"status": "Entraînement lancé"}