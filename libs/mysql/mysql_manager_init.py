import sys
from config_loader import ConfigLoader

class MySQLManager:
    def __init__(self, connection_name: str):
        """Initialise le gestionnaire MySQL avec une connexion spécifique"""
        self.config = ConfigLoader()
        self.connection_name = connection_name
        self.connection = self.config.get_connection(connection_name)

        if not self.connection:
            raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration")
        if self.connection['type'] != 'mysql':
            raise ValueError(f"La connexion '{connection_name}' n'est pas une connexion MySQL")

