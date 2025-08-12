import subprocess
import os
from typing import Optional
from rich.console import Console

console = Console()

def _run_psql(self, query: str, database: Optional[str] = None) -> str:
    """Exécute une requête SQL via psql"""
    db = database or self.database
    cmd = [
        'psql',
        '-h', self.host,
        '-p', str(self.port),
        '-U', self.user,
        '-d', db,
        '-tA',
        '-c', query
    ]
    env = os.environ.copy()
    env['PGPASSWORD'] = self.password
    return subprocess.check_output(cmd, env=env).decode().strip()

