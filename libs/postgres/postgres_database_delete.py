import psycopg2
from psycopg2 import sql

def postgres_database_delete(host, port, user, password, dbname):
    conn = psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        dbname='postgres'
    )
    conn.autocommit = True
    cursor = conn.cursor()

    confirmation = input(f"Êtes-vous sûr de vouloir supprimer la base de données '{dbname}' ? (oui/non) ")
    if confirmation.lower() != 'oui':
        print("Suppression annulée.")
        cursor.close()
        conn.close()
        return

    try:
        cursor.execute(sql.SQL("DROP DATABASE IF EXISTS {}").format(sql.Identifier(dbname)))
        print(f"Base de données '{dbname}' supprimée avec succès.")
    except psycopg2.Error as err:
        print(f"Erreur lors de la suppression de la base de données : {err}")

    cursor.close()
    conn.close()

