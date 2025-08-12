import shutil
import subprocess
from rich.console import Console

console = Console()

def _check_dependencies(self):
    """Vérifie et installe les dépendances si nécessaire"""
    required_cmds = ['createdb', 'dropdb', 'pg_dump', 'pg_restore', 'psql']
    missing = [cmd for cmd in required_cmds if not shutil.which(cmd)]
    if missing:
        console.print("🔧 Installation des dépendances PostgreSQL...")
        if shutil.which('apt-get'):
            subprocess.run(['sudo', 'apt-get', 'update'])
            subprocess.run(['sudo', 'apt-get', 'install', '-y', 'postgresql-client'])
        elif shutil.which('yum'):
            subprocess.run(['sudo', 'yum', 'install', '-y', 'postgresql'])
        elif shutil.which('dnf'):
            subprocess.run(['sudo', 'dnf', 'install', '-y', 'postgresql'])
        elif shutil.which('pacman'):
            subprocess.run(['sudo', 'pacman', '-Sy', '--needed', 'postgresql'])
        elif shutil.which('brew'):
            subprocess.run(['brew', 'install', 'postgresql'])
        else:
            raise RuntimeError("Aucun gestionnaire de paquets pris en charge trouvé")

