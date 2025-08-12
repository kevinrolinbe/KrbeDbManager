import argparse
import sys
from libs.config_loader import ConfigLoader

def connection_list():
    connections = ConfigLoader.get_available_connections()
    if not connections:
        print("Aucune connexion trouvée dans la configuration.")
        return
    print("Connexions disponibles :")
    for name, db_type in connections:
        print(f"- {name} ({db_type})")

def connection_type(connection_name):
    config = ConfigLoader()
    for conn in config.config.get('connections', []):
        if conn['name'] == connection_name:
            return conn['type']
    raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")


def main():
    parser = argparse.ArgumentParser(description="Gestionnaire de bases de données")
    subparsers = parser.add_subparsers(dest="command")

    # Commande pour lister les connexions
    subparsers.add_parser("connection-list", help="Lister les connexions disponibles")

    # Commande pour afficher le type d'une connexion
    parser_type = subparsers.add_parser("connection-type", help="Afficher le type d'une connexion")
    parser_type.add_argument("name", help="Nom de la connexion")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    if args.command == "connection-list":
        connection_list()
    elif args.command == "connection-type":
        try:
            db_type = connection_type(args.name)
            print(f"Type de la connexion '{args.name}' : {db_type}")
        except ValueError as e:
            print(e)
            sys.exit(1)
    # Ici tu pourras ajouter d'autres commandes plus tard

if __name__ == "__main__":
    main()
