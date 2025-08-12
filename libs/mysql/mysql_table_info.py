import sys
from mysql.connector import Error
from .mysql_connect import connect
from .mysql_manager_init import MySQLManager

def table_info(self, table_name: str):
    """Affiche les informations détaillées sur une table MySQL"""
    conn = self.connect()
    cursor = conn.cursor()
    try:
        cursor.execute(f"DESCRIBE {table_name}")
        columns = cursor.fetchall()
        if not columns:
            print(f"Table '{table_name}' non trouvée")
            return
        print(f"\nStructure de la table '{table_name}':")
        print("\nColonnes:")
        for col in columns:
            print(f"- {col[0]}: {col[1]} {'NULL' if col[2] == 'YES' else 'NOT NULL'} {col[3] or ''}")
        cursor.execute(f"SHOW INDEX FROM {table_name}")
        indexes = cursor.fetchall()
        if indexes:
            print("\nIndex:")
            current_index = None
            for idx in indexes:
                if idx[2] != current_index:
                    current_index = idx[2]
                    print(f"- {current_index}: {idx[4]}")
        cursor.execute(f"""
            SELECT
                COLUMN_NAME,
                CONSTRAINT_NAME,
                REFERENCED_TABLE_NAME,
                REFERENCED_COLUMN_NAME
            FROM
                INFORMATION_SCHEMA.KEY_COLUMN_USAGE
            WHERE
                TABLE_SCHEMA = '{self.connection['database']}'
                AND TABLE_NAME = '{table_name}'
                AND REFERENCED_TABLE_NAME IS NOT NULL
        """)
        foreign_keys = cursor.fetchall()
        if foreign_keys:
            print("\nClés étrangères:")
            for fk in foreign_keys:
                print(f"- {fk[0]} -> {fk[2]}.{fk[3]}")
    except Error as e:
        print(f"Erreur lors de l'affichage des informations de la table: {e}")
    finally:
        cursor.close()
        conn.close()

