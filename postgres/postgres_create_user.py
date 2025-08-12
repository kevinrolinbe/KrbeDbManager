from rich.console import Console

console = Console()

def create_user(self, username: str, password: str):
    """Crée un nouvel utilisateur"""
    console.print(f"👤 Création de l'utilisateur {username}...")
    self._run_psql(f"CREATE ROLE \"{username}\" LOGIN PASSWORD '{password}';", database="postgres")

