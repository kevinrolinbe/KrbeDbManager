import sys
from typing import Optional
from mysql.connector import Error
from .mysql_connect import connect
from .mysql_manager_init import MySQLManager

def grant_privileges(self, username: str, privileges: str, database: Optional[str] = None, schema: str = "*"):
    """Accorde des privilèges à un utilisateur MySQL"""
    conn = self.connect()
    cursor = conn.cursor()
    try:
        valid_privileges = [
            "ALL", "SELECT", "INSERT", "UPDATE", "DELETE", "CREATE", "DROP",
            "RELOAD", "SHUTDOWN", "PROCESS", "FILE", "GRANT", "REFERENCES",
            "INDEX", "ALTER", "SHOW DATABASES", "SUPER", "CREATE TEMPORARY TABLES",
            "LOCK TABLES", "EXECUTE", "REPLICATION SLAVE", "REPLICATION CLIENT",
            "CREATE VIEW", "SHOW VIEW", "CREATE ROUTINE", "ALTER ROUTINE",
            "CREATE USER", "EVENT", "TRIGGER", "CREATE TABLESPACE"
        ]
        privileges_list = [p.strip() for p in privileges.split(",")]
        for priv in privileges_list:
            if priv not in valid_privileges:
                print(f"Privilège invalide: {priv}")
                print(f"Privilèges valides: {', '.join(valid_privileges)}")
                sys.exit(1)
        target_db = database or self.connection['database']
        grant_cmd = f"GRANT {privileges} ON {target_db}.{schema} TO '{username}'@'%'"
        cursor.execute(grant_cmd)
        cursor.execute("FLUSH PRIVILEGES")
        print(f"Privilèges accordés avec succès à '{username}'")
    except Error as e:
        print(f"Erreur lors de l'attribution des privilèges: {e}")
        sys.exit(1)
    finally:
        cursor.close()
        conn.close()

