import mysql.connector

def mysql_database_create(host, port, user, password, dbname):
    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password
    )
    cursor = conn.cursor()

    try:
        cursor.execute(f"CREATE DATABASE {dbname}")
        print(f"Base de données '{dbname}' créée avec succès.")
    except mysql.connector.Error as err:
        print(f"Erreur lors de la création de la base de données : {err}")

    cursor.close()
    conn.close()
