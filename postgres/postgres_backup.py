from datetime import datetime
import subprocess
import docker
from rich.console import Console

console = Console()

def backup(self):
    """Crée un dump de la base de données"""
    filename = f"{self.database}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.dump"
    out_path = self.dump_dir / filename
    console.print(f"📦 Sauvegarde de {self.database} dans {out_path}")
    if self.use_docker:
        client = docker.from_env()
        client.containers.run(
            self.docker_image,
            f"pg_dump -h {self.host} -p {self.port} -U {self.user} --format=custom --file=/dumps/{filename} {self.database}",
            environment={
                'PGPASSWORD': self.password,
                'PGSSLMODE': 'require'
            },
            volumes={str(self.dump_dir): {'bind': '/dumps', 'mode': 'rw'}},
            remove=True
        )
    else:
        subprocess.run([
            'pg_dump',
            '-h', self.host,
            '-p', str(self.port),
            '-U', self.user,
            '--format=custom',
            '--file', str(out_path),
            self.database
        ], env={'PGPASSWORD': self.password})

