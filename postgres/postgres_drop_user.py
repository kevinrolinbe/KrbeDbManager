from rich.console import Console

console = Console()

def drop_user(self, username: str):
    """Supprime un utilisateur"""
    console.print(f"🗑️ Suppression de l'utilisateur {username}...")
    self._run_psql(f"DROP ROLE IF EXISTS \"{username}\";", database="postgres")

