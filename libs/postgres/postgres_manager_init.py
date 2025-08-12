import os
import sys
import shutil
from pathlib import Path
from config_loader import ConfigLoader
from rich.console import Console

console = Console()

class PostgresManager:
    def __init__(self, connection_name: str):
        self.config = ConfigLoader()
        self.conn_config = self.config.get_connection(connection_name)
        if self.conn_config['type'] != 'postgres':
            raise ValueError(f"La connexion {connection_name} n'est pas de type PostgreSQL")
        self.host = self.conn_config['host']
        self.port = self.conn_config['port']
        self.user = self.conn_config['user']
        self.password = self.conn_config['password']
        self.database = self.conn_config['database']
        self.version = self.conn_config.get('version', '15')
        self.dump_dir = Path(self.conn_config.get('dump_dir', 'dumps'))
        self.dump_dir.mkdir(exist_ok=True)
        self._check_dependencies()
        self.use_docker = False
        self.docker_image = None
        self._check_version_compatibility()

