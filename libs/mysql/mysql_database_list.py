import mysql.connector

def mysql_database_list(host, port, user, password):
    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password
    )
    cursor = conn.cursor()
    cursor.execute("SHOW DATABASES")
    dbs = [db[0] for db in cursor.fetchall()]
    print("Bases de données MySQL :")
    for db in dbs:
        # Nombre de tables
        cursor.execute(f"SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = '{db}'")
        nb_tables = cursor.fetchone()[0]
        # Taille totale (en Mo)
        cursor.execute(f"""
            SELECT IFNULL(ROUND(SUM(data_length + index_length) / 1024 / 1024, 2), 0)
            FROM information_schema.tables
            WHERE table_schema = '{db}'
        """)
        size_mb = cursor.fetchone()[0]
        # Encodage
        cursor.execute(f"SELECT DEFAULT_CHARACTER_SET_NAME FROM information_schema.SCHEMATA WHERE SCHEMA_NAME = '{db}'")
        charset = cursor.fetchone()
        charset = charset[0] if charset else 'N/A'
        print(f"- {db} | Tables: {nb_tables} | Taille: {size_mb} Mo | Encodage: {charset}")
    cursor.close()
    conn.close()
