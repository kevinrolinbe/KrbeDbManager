import sys
from mysql.connector import Error
from .mysql_connect import connect
from .mysql_manager_init import MySQLManager

def create_user(self, username: str, password: str):
    """Crée un nouvel utilisateur MySQL"""
    conn = self.connect()
    cursor = conn.cursor()
    try:
        cursor.execute(f"CREATE USER '{username}'@'%' IDENTIFIED BY '{password}'")
        cursor.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON {self.connection['database']}.* TO '{username}'@'%'")
        cursor.execute("FLUSH PRIVILEGES")
        print(f"Utilisateur '{username}' créé avec succès")
    except Error as e:
        print(f"Erreur lors de la création de l'utilisateur: {e}")
        sys.exit(1)
    finally:
        cursor.close()
        conn.close()

