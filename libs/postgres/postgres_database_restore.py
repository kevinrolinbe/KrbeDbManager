import subprocess
import os
import psycopg2
from psycopg2 import sql
import datetime

def postgres_database_restore(host, port, user, password, dbname, file):
    # Vérifier si psql est disponible
    if subprocess.call(['which', 'psql'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        print("psql n'est pas installé dans le conteneur.")
        return

    # Vérifier si la base de données existe
    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            dbname='postgres'
        )
        conn.autocommit = True
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (dbname,))
        if not cursor.fetchone():
            print(f"La base de données '{dbname}' n'existe pas.")
            cursor.close()
            conn.close()
            return
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Erreur lors de la connexion à PostgreSQL : {e}")
        return

    # Exécuter la restauration
    try:
        with open(file, 'r') as f:
            result = subprocess.run([
                'psql',
                f'-h{host}',
                f'-p{port}',
                f'-U{user}',
                dbname
            ], env={**os.environ, 'PGPASSWORD': password}, stdin=f, stderr=subprocess.PIPE, text=True)
        if result.returncode == 0:
            print(f"Restauration de la base '{dbname}' réussie depuis {file}.")
        else:
            print(f"Erreur lors de la restauration : {result.stderr}")
    except Exception as e:
        print(f"Erreur lors de l'exécution de psql : {e}")
