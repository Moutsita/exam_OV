# Stage 1: Build
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Final
FROM python:3.11-slim
WORKDIR /app

# Création de l'utilisateur pour l'examen
RUN useradd -m dituser
USER dituser

# On récupère les librairies installées
COPY --from=builder /usr/local/lib/python3.11/site-packages /home/dituser/.local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /home/dituser/.local/bin

COPY . .

ENV PATH=/home/dituser/.local/bin:$PATH
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]