from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Service Livres - DIT")

class Book(BaseModel):
    id: int
    title: str
    author: str
    isbn: str

# Simulation de base de données (on passera à PostgreSQL plus tard)
db_books = []

@app.get("/books", response_model=List[Book])
def get_books():
    return db_books

@app.post("/books")
def add_book(book: Book):
    db_books.append(book)
    return {"message": "Livre ajouté avec succès !"}