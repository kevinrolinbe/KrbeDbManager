import json
import os
from typing import List, Dict, Optional, Union

class ConfigLoader:
    def __init__(self, config_file="config.json"):
        self.config_file = config_file
        self.is_docker = self._is_running_in_docker()
        self.config = self._load_config()

    def _is_running_in_docker(self) -> bool:
        """
        Vérifie si le code s'exécute dans un conteneur Docker.
        
        Returns:
            bool: True si dans un conteneur Docker, False sinon
        """
        # Vérifie la présence du fichier .dockerenv
        if os.path.exists('/.dockerenv'):
            return True
            
        # Vérifie le cgroup
        try:
            with open('/proc/1/cgroup', 'r') as f:
                return 'docker' in f.read()
        except:
            pass
            
        return False

    def _transform_host(self, host: str) -> str:
        """
        Transforme l'hôte si nécessaire en fonction de l'environnement.
        
        Args:
            host (str): Nom d'hôte original
            
        Returns:
            str: Nom d'hôte transformé si nécessaire
        """
        if self.is_docker and host.lower() in ['localhost', '127.0.0.1']:
            return 'host.docker.internal'
        return host

    def _load_config(self) -> dict:
        """Charge la configuration depuis le fichier JSON."""
        if not os.path.exists(self.config_file):
            raise FileNotFoundError(f"Le fichier de configuration {self.config_file} n'existe pas.")
        
        with open(self.config_file, 'r') as f:
            config = json.load(f)
            
        # Transforme les hôtes si nécessaire
        for conn in config.get('connections', []):
            if 'host' in conn:
                conn['host'] = self._transform_host(conn['host'])
                
        return config

    def get_connection(self, name: str) -> dict:
        """
        Retourne la configuration d'une connexion spécifique par son nom.
        
        Args:
            name (str): Nom de la connexion
            
        Returns:
            dict: Configuration de la connexion
        """
        for conn in self.config.get('connections', []):
            if conn.get('name') == name:
                return conn
        raise ValueError(f"La connexion '{name}' n'existe pas. "
                       f"Connexions disponibles: {self.list_connection_names()}")

    def get_connections_by_type(self, db_type: str) -> List[dict]:
        """
        Retourne toutes les connexions d'un type spécifique.
        
        Args:
            db_type (str): Type de base de données ('mysql' ou 'postgres')
            
        Returns:
            List[dict]: Liste des configurations de connexion
        """
        if db_type.lower() not in ['mysql', 'postgres']:
            raise ValueError("Le type de base de données doit être 'mysql' ou 'postgres'")
        
        return [conn for conn in self.config.get('connections', [])
                if conn.get('type') == db_type.lower()]

    def get_default_connection(self, db_type: str) -> dict:
        """
        Retourne la connexion par défaut pour un type de base de données.
        
        Args:
            db_type (str): Type de base de données ('mysql' ou 'postgres')
            
        Returns:
            dict: Configuration de la connexion par défaut
        """
        connections = self.get_connections_by_type(db_type)
        if not connections:
            raise ValueError(f"Aucune connexion de type '{db_type}' n'a été trouvée")
        
        # Cherche une connexion avec 'default' dans le nom
        for conn in connections:
            if 'default' in conn.get('name', '').lower():
                return conn
        
        # Si pas de connexion par défaut trouvée, retourne la première
        return connections[0]

    def list_connections(self, db_type: Optional[str] = None) -> Dict[str, List[str]]:
        """
        Liste toutes les connexions disponibles ou pour un type spécifique.
        
        Args:
            db_type (str, optional): Type de base de données ('mysql' ou 'postgres')
            
        Returns:
            Dict[str, List[str]]: Dictionnaire des connexions disponibles
        """
        if db_type:
            if db_type.lower() not in ['mysql', 'postgres']:
                raise ValueError("Le type de base de données doit être 'mysql' ou 'postgres'")
            return {
                db_type: [conn['name'] for conn in self.get_connections_by_type(db_type)]
            }
        
        connections = self.config.get('connections', [])
        result = {'mysql': [], 'postgres': []}
        for conn in connections:
            conn_type = conn.get('type')
            if conn_type in result:
                result[conn_type].append(conn['name'])
        return result

    def list_connection_names(self) -> List[str]:
        """
        Liste les noms de toutes les connexions disponibles.
        
        Returns:
            List[str]: Liste des noms de connexion
        """
        return [conn['name'] for conn in self.config.get('connections', [])]

    def get_mysql_config(self, connection_name="default"):
        """
        Retourne la configuration MySQL pour une connexion spécifique.
        
        Args:
            connection_name (str): Nom de la connexion (ex: 'default', 'production', 'staging')
        
        Returns:
            dict: Configuration de la connexion MySQL
        """
        mysql_configs = self.config.get('mysql', {})
        if connection_name not in mysql_configs:
            raise ValueError(f"La connexion MySQL '{connection_name}' n'existe pas. "
                           f"Connexions disponibles: {list(mysql_configs.keys())}")
        return mysql_configs[connection_name]

    def get_postgres_config(self, connection_name="default"):
        """
        Retourne la configuration PostgreSQL pour une connexion spécifique.
        
        Args:
            connection_name (str): Nom de la connexion (ex: 'default', 'production', 'staging')
        
        Returns:
            dict: Configuration de la connexion PostgreSQL
        """
        postgres_configs = self.config.get('postgres', {})
        if connection_name not in postgres_configs:
            raise ValueError(f"La connexion PostgreSQL '{connection_name}' n'existe pas. "
                           f"Connexions disponibles: {list(postgres_configs.keys())}")
        return postgres_configs[connection_name]

    def get_db_config(self, db_type, connection_name="default"):
        """
        Retourne la configuration pour un type de base de données et une connexion spécifiques.
        
        Args:
            db_type (str): Type de base de données ('mysql' ou 'postgres')
            connection_name (str): Nom de la connexion (ex: 'default', 'production', 'staging')
        
        Returns:
            dict: Configuration de la connexion
        """
        if db_type.lower() not in ['mysql', 'postgres']:
            raise ValueError("Le type de base de données doit être 'mysql' ou 'postgres'")
        
        db_configs = self.config.get(db_type.lower(), {})
        if connection_name not in db_configs:
            raise ValueError(f"La connexion {db_type} '{connection_name}' n'existe pas. "
                           f"Connexions disponibles: {list(db_configs.keys())}")
        return db_configs[connection_name]

    def get_available_connections(config_file="config.json") -> list:
        """
        Retourne la liste des connexions disponibles sous forme de tuples (nom, type).
        """
        loader = ConfigLoader(config_file)
        return [(conn['name'], conn['type']) for conn in loader.config.get('connections', [])]
