import subprocess
import shutil
from rich.console import Console

console = Console()

def _check_version_compatibility(self):
    """Vérifie la compatibilité des versions client/serveur"""
    try:
        server_ver = self._run_psql("SHOW server_version;", database="postgres")
        server_major = server_ver.split('.')[0]
        client_ver = subprocess.check_output(['pg_dump', '--version']).decode().split()[2]
        client_major = client_ver.split('.')[0]
        if client_major != server_major:
            console.print(f"⚠️ Mismatch client ({client_major}) vs serveur ({server_major})")
            if shutil.which('docker'):
                console.print(f"🐳 Utilisation de Docker postgres:{server_major}")
                self.use_docker = True
                self.docker_image = f"postgres:{server_major}"
            else:
                raise RuntimeError("Impossible d'aligner les versions client/serveur")
    except Exception as e:
        console.print(f"⚠️ Erreur lors de la vérification des versions: {e}")

