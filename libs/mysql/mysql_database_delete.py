import mysql.connector

def mysql_database_delete(host, port, user, password, dbname):
    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password
    )
    cursor = conn.cursor()

    confirmation = input(f"Êtes-vous sûr de vouloir supprimer la base de données '{dbname}' ? (oui/non) ")
    if confirmation.lower() != 'oui':
        print("Suppression annulée.")
        cursor.close()
        conn.close()
        return

    try:
        cursor.execute(f"DROP DATABASE IF EXISTS `{dbname}`")
        print(f"Base de données '{dbname}' supprimée avec succès.")
    except mysql.connector.Error as err:
        print(f"Erreur lors de la suppression de la base de données : {err}")

    cursor.close()
    conn.close()
