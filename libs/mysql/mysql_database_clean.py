import mysql.connector

def mysql_database_clean(host, port, user, password, dbname):
    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password
    )
    cursor = conn.cursor()

    confirmation = input(f"Êtes-vous sûr de vouloir nettoyer la base de données '{dbname}' ? (oui/non) ")
    if confirmation.lower() != 'oui':
        print("Nettoyage annulé.")
        cursor.close()
        conn.close()
        return

    try:
        cursor.execute(f"DROP DATABASE IF EXISTS `{dbname}`")
        cursor.execute(f"CREATE DATABASE `{dbname}`")
        print(f"Base de données '{dbname}' nettoyée avec succès.")
    except mysql.connector.Error as err:
        print(f"Erreur lors du nettoyage de la base de données : {err}")

    cursor.close()
    conn.close()
