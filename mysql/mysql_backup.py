import sys
import os
import subprocess
from datetime import datetime
from .mysql_manager_init import MySQLManager

def backup(self):
    """Crée une sauvegarde de la base de données"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    dump_file = f"dumps/{self.connection['database']}_{timestamp}.sql"
    os.makedirs("dumps", exist_ok=True)
    cmd = [
        "mysqldump",
        f"--host={self.connection['host']}",
        f"--port={self.connection['port']}",
        f"--user={self.connection['user']}",
        f"--password={self.connection['password']}",
        "--no-tablespaces",
        self.connection['database'],
        f"--result-file={dump_file}"
    ]
    try:
        subprocess.run(cmd, check=True)
        print(f"Sauvegarde créée avec succès: {dump_file}")
    except subprocess.CalledProcessError as e:
        print(f"Erreur lors de la création de la sauvegarde: {e}")
        sys.exit(1)

