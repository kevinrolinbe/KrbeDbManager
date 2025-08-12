FROM python:3.11-slim

# Installation des dépendances système
RUN apt-get update && apt-get install -y \
    postgresql-client \
    default-mysql-client \
    && rm -rf /var/lib/apt/lists/*

# Création du répertoire de travail
WORKDIR /app

# Copie des fichiers de dépendances
COPY requirements.txt .

# Installation des dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source
COPY . .

# Configuration des permissions
#RUN chmod +x dbmanager.py

# Ajout du répertoire courant au PYTHONPATH
ENV PYTHONPATH=/app

# Point d'entrée par défaut
#ENTRYPOINT ["python3", "/app/dbmanager.py"]