from rich.console import Console
import subprocess

console = Console()

def drop_database(self):
    """Supprime une base de données"""
    console.print(f"🗑️ Suppression de la base {self.database}...")
    subprocess.run([
        'dropdb',
        '-h', self.host,
        '-p', str(self.port),
        '-U', self.user,
        self.database
    ], env={'PGPASSWORD': self.password})

