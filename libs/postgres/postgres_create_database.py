from rich.console import Console
import subprocess

console = Console()

def create_database(self):
    """Crée une nouvelle base de données"""
    console.print(f"📦 Création de la base {self.database}...")
    subprocess.run([
        'createdb',
        '-h', self.host,
        '-p', str(self.port),
        '-U', self.user,
        self.database
    ], env={'PGPASSWORD': self.password})

