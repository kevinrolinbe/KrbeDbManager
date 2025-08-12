from rich.console import Console
from pathlib import Path

console = Console()

def _choose_dump(self) -> str:
    """Permet à l'utilisateur de choisir un dump"""
    dumps = list(self.dump_dir.glob(f"{self.database}_*.dump"))
    if not dumps:
        raise RuntimeError(f"Aucun dump trouvé pour {self.database} dans {self.dump_dir}")
    console.print("Dumps disponibles :")
    for i, dump in enumerate(dumps, 1):
        console.print(f"{i}) {dump}")
    while True:
        try:
            choice = int(input("Choisissez un numéro : "))
            if 1 <= choice <= len(dumps):
                return str(dumps[choice - 1])
        except ValueError:
            pass
        console.print("Choix invalide")

