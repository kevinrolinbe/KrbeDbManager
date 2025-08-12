FROM python:3.11-slim

# Ajout du dépôt officiel PostgreSQL et installation de la clé
RUN apt-get update && \
    apt-get install -y wget gnupg lsb-release && \
    sh -c 'echo "deb http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list' && \
    wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | apt-key add - && \
    apt-get update && \
    apt-get install -y \
    postgresql-client-16 \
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