import subprocess
import os
import psycopg2
from psycopg2 import sql
import datetime

def postgres_database_dump(host, port, user, password, dbname, path=None):
    # Vérifier si pg_dump est disponible
    if subprocess.call(['which', 'pg_dump'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        print("pg_dump n'est pas installé dans le conteneur.")
        return

    # Vérifier si la base de données existe
    conn = psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        dbname=dbname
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

    # Générer le nom du fichier de dump
    if path is None:
        path = os.getcwd()
    dump_file = f"{dbname}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.sql"
    dump_path = os.path.join(path, dump_file)

    # Exécuter pg_dump
    try:
        with open(dump_path, 'w') as f:
            result = subprocess.run([
                'pg_dump',
                f'-h{host}',
                f'-p{port}',
                f'-U{user}',
                dbname
            ], env={**os.environ, 'PGPASSWORD': password}, stdout=f, stderr=subprocess.PIPE, text=True)
        if result.returncode == 0:
            print(f"Dump de la base '{dbname}' réussi : {dump_path}")
        else:
            print(f"Erreur lors du dump : {result.stderr}")
    except Exception as e:
        print(f"Erreur lors de l'exécution de pg_dump : {e}")
