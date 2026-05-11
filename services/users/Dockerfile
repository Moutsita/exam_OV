# Stage 1: Build
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Final
FROM python:3.11-slim
WORKDIR /app

# Création d'un utilisateur non-root pour la sécurité 
RUN groupadd -r dituser && useradd -r -g dituser dituser
USER dituser

COPY --from=builder /home/dituser/.local /home/dituser/.local
COPY . .

ENV PATH=/home/dituser/.local/bin:$PATH
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]