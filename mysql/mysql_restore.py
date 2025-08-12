import sys
import os
import subprocess
from .mysql_manager_init import MySQLManager

def restore(self, dump_file: str):
    """Restaure une sauvegarde dans la base de données"""
    if not os.path.exists(dump_file):
        print(f"Le fichier de sauvegarde {dump_file} n'existe pas")
        sys.exit(1)
    cmd = [
        "mysql",
        f"--host={self.connection['host']}",
        f"--port={self.connection['port']}",
        f"--user={self.connection['user']}",
        f"--password={self.connection['password']}",
        self.connection['database'],
        f"< {dump_file}"
    ]
    try:
        subprocess.run(" ".join(cmd), shell=True, check=True)
        print(f"Restauration effectuée avec succès depuis {dump_file}")
    except subprocess.CalledProcessError as e:
        print(f"Erreur lors de la restauration: {e}")
        sys.exit(1)

