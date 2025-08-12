import os
import subprocess
import docker
from rich.console import Console

console = Console()

def restore(self, dump_file: str = None):
    """Restaure un dump dans la base de données"""
    if not dump_file:
        dump_file = self._choose_dump()
    console.print(f"🔄 Restauration de {dump_file} dans la base {self.database}")
    self.clean_database()
    if self.use_docker:
        client = docker.from_env()
        client.containers.run(
            self.docker_image,
            f"pg_restore -h {self.host} -p {self.port} -U {self.user} --dbname={self.database} --no-owner /dumps/{os.path.basename(dump_file)}",
            environment={
                'PGPASSWORD': self.password,
                'PGSSLMODE': 'require'
            },
            volumes={str(os.path.dirname(dump_file)): {'bind': '/dumps', 'mode': 'rw'}},
            remove=True
        )
    else:
        subprocess.run([
            'pg_restore',
            '-h', self.host,
            '-p', str(self.port),
            '-U', self.user,
            '--dbname', self.database,
            '--no-owner',
            dump_file
        ], env={'PGPASSWORD': self.password})

