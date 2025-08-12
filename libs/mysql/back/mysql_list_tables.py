import sys
from mysql.connector import Error
from .mysql_connect import connect
from .mysql_manager_init import MySQLManager

def list_tables(self):
    """Liste toutes les tables de la base de données"""
    conn = self.connect()
    cursor = conn.cursor()
    try:
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        if not tables:
            print("Aucune table trouvée dans la base de données")
            return
        print("\nTables dans la base de données:")
        for table in tables:
            print(f"- {table[0]}")
    except Error as e:
        print(f"Erreur lors de la liste des tables: {e}")
    finally:
        cursor.close()
        conn.close()

