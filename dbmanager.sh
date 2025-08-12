#!/bin/bash

# Script de gestion centralisée pour le projet KrbeDbManager
# Usage :
#   ./dbmanager.sh up         # Lance les services Docker
#   ./dbmanager.sh down       # Stoppe les services Docker
#   ./dbmanager.sh db ...     # Exécute une commande dbmanager.py dans le conteneur Python
#   ./dbmanager.sh logs       # Affiche les logs Docker
#   ./dbmanager.sh bash       # Ouvre un shell dans le conteneur Python

set -e

PROJECT_NAME="krbedbmanager"
PYTHON_SERVICE="dbmanager"

case "$1" in
  up)
    echo "[DOCKER] Lancement des services..."
    docker compose up -d
    ;;
  down)
    echo "[DOCKER] Arrêt des services..."
    docker compose down
    ;;
  db)
    shift
    echo "[DOCKER] Exécution : python dbmanager.py $@"
    docker compose exec $PYTHON_SERVICE python dbmanager.py "$@"
    ;;
  logs)
    docker compose logs -f
    ;;
  bash)
    docker compose exec $PYTHON_SERVICE bash
    ;;
  *)
    echo "Usage : $0 {up|down|db <args>|logs|bash}"
    exit 1
    ;;
esac

