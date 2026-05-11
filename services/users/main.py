from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Service Utilisateurs - DIT")

class User(BaseModel):
    id: int
    nom: str
    type: str # Étudiant, Professeur, Personnel

# Simulation de base de données (on passera à PostgreSQL plus tard)
db_users = []

@app.get("/users", response_model=List[User])
def get_users():
    return db_users

@app.post("/users")
def add_user(user: User):
    db_users.append(user)
    return {"message": "Utilisateur ajouté !"}