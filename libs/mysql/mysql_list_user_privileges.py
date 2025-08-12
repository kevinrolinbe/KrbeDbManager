import sys
from mysql.connector import Error
from .mysql_connect import connect
from .mysql_manager_init import MySQLManager

def list_user_privileges(self, username: str):
    """Liste les privilèges d'un utilisateur MySQL"""
    conn = self.connect()
    cursor = conn.cursor()
    try:
        cursor.execute(f"SHOW GRANTS FOR '{username}'@'%'")
        privileges = cursor.fetchall()
        if not privileges:
            print(f"Aucun privilège trouvé pour l'utilisateur '{username}'")
            return
        print(f"\nPrivilèges de l'utilisateur '{username}':")
        for priv in privileges:
            print(f"- {priv[0]}")
    except Error as e:
        print(f"Erreur lors de la liste des privilèges: {e}")
    finally:
        cursor.close()
        conn.close()

