import psycopg2
from psycopg2 import sql

def postgres_database_create(host, port, user, password, dbname):
    conn = psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        dbname='postgres'
    )
    conn.autocommit = True
    cursor = conn.cursor()

    try:
        cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(dbname)))
        print(f"Base de données '{dbname}' créée avec succès.")
    except psycopg2.Error as err:
        print(f"Erreur lors de la création de la base de données : {err}")

    cursor.close()
    conn.close()

