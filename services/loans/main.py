from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date
from typing import List

app = FastAPI(title="Service Emprunts - DIT")

class Loan(BaseModel):
    id: int
    book_id: int
    user_id: int
    loan_date: date
    return_date: date = None

db_loans = []

@app.get("/loans", response_model=List[Loan])
def get_loans():
    return db_loans

@app.post("/loans")
def create_loan(loan: Loan):
    db_loans.append(loan)
    return {"message": "Emprunt enregistré !"}

# Route pour exporter les données (Utile pour la partie DVC plus tard)
@app.get("/loans/export")
def export_loans():
    # C'est ici que nous générerons le fichier loans.csv pour le ML
    return {"message": "Données prêtes pour l'export"}