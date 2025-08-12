import sys
import mysql.connector
from mysql.connector import Error
from .mysql_manager_init import MySQLManager

def connect(self) -> mysql.connector.MySQLConnection:
    """Établit une connexion à la base de données MySQL"""
    try:
        conn = mysql.connector.connect(
            host=self.connection['host'],
            port=self.connection['port'],
            user=self.connection['user'],
            password=self.connection['password'],
            database=self.connection['database']
        )
        return conn
    except Error as e:
        print(f"Erreur de connexion à MySQL: {e}")
        sys.exit(1)

