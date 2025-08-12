import psycopg2
from psycopg2 import sql

def postgres_database_list(host, port, user, password):
    conn = psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        dbname='postgres'
    )
    conn.autocommit = True
    cursor = conn.cursor()
    cursor.execute("SELECT datname FROM pg_database WHERE datistemplate = false;")
    dbs = [db[0] for db in cursor.fetchall()]
    print("Bases de données PostgreSQL :")
    for db in dbs:
        # Connexion à la base spécifique
        db_conn = psycopg2.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            dbname=db
        )
        db_cursor = db_conn.cursor()
        # Nombre de tables
        db_cursor.execute("""
            SELECT count(*) FROM information_schema.tables WHERE table_schema = 'public';
        """)
        nb_tables = db_cursor.fetchone()[0]
        # Taille totale (en Mo)
        db_cursor.execute("""
            SELECT ROUND(SUM(pg_total_relation_size(quote_ident(schemaname)||'.'||quote_ident(tablename))) / 1024 / 1024, 2)
            FROM pg_tables
            WHERE schemaname = 'public';
        """)
        size_mb = db_cursor.fetchone()[0] or 0
        # Encodage
        db_cursor.execute("SELECT pg_encoding_to_char(encoding) FROM pg_database WHERE datname = %s;", (db,))
        charset = db_cursor.fetchone()
        charset = charset[0] if charset else 'N/A'
        print(f"- {db} | Tables: {nb_tables} | Taille: {size_mb} Mo | Encodage: {charset}")
        db_cursor.close()
        db_conn.close()
    cursor.close()
    conn.close()

