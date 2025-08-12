import argparse
import sys
from libs.config_loader import ConfigLoader
from libs.mysql import *
from libs.postgres import *

file_path = "files"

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

def database_list(connection_name):
    config = ConfigLoader()
    connection = config.get_connection(connection_name)
    if not connection:
        raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")

    db_type = connection['type']
    if db_type == 'mysql':
        mysql_database_list(connection['host'],connection['port'], connection['user'], connection['password'])
    elif db_type == 'postgres':
        postgres_database_list(connection['host'],connection['port'], connection['user'], connection['password'])
    else:
        raise ValueError(f"Type de base de données inconnu : {db_type}")

def database_create(connection_name, dbname):
    config = ConfigLoader()
    connection = config.get_connection(connection_name)
    if not connection:
        raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")

    db_type = connection['type']
    if db_type == 'mysql':
        mysql_database_create(connection['host'], connection['port'], connection['user'], connection['password'], dbname)
    elif db_type == 'postgres':
        postgres_database_create(connection['host'], connection['port'], connection['user'], connection['password'], dbname)
    else:
        raise ValueError(f"Type de base de données inconnu : {db_type}")

def database_delete(connection_name, dbname):
    config = ConfigLoader()
    connection = config.get_connection(connection_name)
    if not connection:
        raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")

    db_type = connection['type']
    if db_type == 'mysql':
        mysql_database_delete(connection['host'], connection['port'], connection['user'], connection['password'], dbname)
    elif db_type == 'postgres':
        postgres_database_delete(connection['host'], connection['port'], connection['user'], connection['password'], dbname)
    else:
        raise ValueError(f"Type de base de données inconnu : {db_type}")

def database_clean(connection_name, dbname):
    config = ConfigLoader()
    connection = config.get_connection(connection_name)
    if not connection:
        raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")

    db_type = connection['type']
    if db_type == 'mysql':
        mysql_database_clean(connection['host'], connection['port'], connection['user'], connection['password'], dbname)
    elif db_type == 'postgres':
        postgres_database_clean(connection['host'], connection['port'], connection['user'], connection['password'], dbname)
    else:
        raise ValueError(f"Type de base de données inconnu : {db_type}")

def database_dump(connection_name, dbname):
    config = ConfigLoader()
    connection = config.get_connection(connection_name)
    if not connection:
        raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")

    db_type = connection['type']
    if db_type == 'mysql':
        mysql_database_dump(connection['host'], connection['port'], connection['user'], connection['password'], dbname, file_path)
    elif db_type == 'postgres':
        postgres_database_dump(connection['host'], connection['port'], connection['user'], connection['password'], dbname, file_path)
    else:
        raise ValueError(f"Type de base de données inconnu : {db_type}")

def database_restore(connection_name, dbname, file):
    config = ConfigLoader()
    connection = config.get_connection(connection_name)
    if not connection:
        raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")

    if not file:
        raise ValueError("Le fichier de sauvegarde est requis pour la restauration.")
    if not os.path.exists(file):
        raise FileNotFoundError(f"Le fichier de sauvegarde {file} n'existe pas.")
    if not os.path.isfile(file):
        raise ValueError(f"{file} n'est pas un fichier valide.")

    db_type = connection['type']
    if db_type == 'mysql':
        mysql_database_restore(connection['host'], connection['port'], connection['user'], connection['password'], dbname, file)
    elif db_type == 'postgres':
        postgres_database_restore(connection['host'], connection['port'], connection['user'], connection['password'], dbname, file)
    else:
        raise ValueError(f"Type de base de données inconnu : {db_type}")

def main():
    parser = argparse.ArgumentParser(description="Gestionnaire de bases de données")
    subparsers = parser.add_subparsers(dest="command")

    # Commande pour lister les connexions
    subparsers.add_parser("connection-list", help="Lister les connexions disponibles")

    # Commande pour afficher le type d'une connexion
    parser_type = subparsers.add_parser("connection-type", help="Afficher le type d'une connexion")
    parser_type.add_argument("name", help="Nom de la connexion")

    # Commande pour lister les bases de données d'une connexion
    parser_db_list = subparsers.add_parser("database-list", help="Lister les bases de données d'une connexion")
    parser_db_list.add_argument("name", help="Nom de la connexion")

    # Commande pour créer une base de données
    parser_db_create = subparsers.add_parser("database-create", help="Créer une base de données")
    parser_db_create.add_argument("name", help="Nom de la connexion")
    parser_db_create.add_argument("dbname", help="Nom de la base de données à créer")

    # Commande pour supprimer une base de données
    parser_db_delete = subparsers.add_parser("database-delete", help="Supprimer une base de données")
    parser_db_delete.add_argument("name", help="Nom de la connexion")
    parser_db_delete.add_argument("dbname", help="Nom de la base de données à supprimer")

    # Commande pour nettoyer une base de données
    parser_db_clean = subparsers.add_parser("database-clean", help="Nettoyer une base de données")
    parser_db_clean.add_argument("name", help="Nom de la connexion")
    parser_db_clean.add_argument("dbname", help="Nom de la base de données à nettoyer")

    # Commande pour créer un dump de la base de données
    parser_db_dump = subparsers.add_parser("database-dump", help="Créer un dump de la base de données")
    parser_db_dump.add_argument("name", help="Nom de la connexion")
    parser_db_dump.add_argument("dbname", help="Nom de la base de données à dumper")

    # Commande pour restaurer une base de données à partir d'un dump
    parser_db_restore = subparsers.add_parser("database-restore", help="Restaurer une base de données à partir d'un dump")
    parser_db_restore.add_argument("name", help="Nom de la connexion")
    parser_db_restore.add_argument("dbname", help="Nom de la base de données à restaurer")
    parser_db_restore.add_argument("file", help="Chemin du fichier de sauvegarde")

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
    elif args.command == "database-list":
        try:
            database_list(args.name)
        except Exception as e:
            print(e)
            sys.exit(1)
    elif args.command == "database-create":
        try:
            database_create(args.name, args.dbname)
        except Exception as e:
            print(e)
            sys.exit(1)
    elif args.command == "database-delete":
        try:
            database_delete(args.name, args.dbname)
        except Exception as e:
            print(e)
            sys.exit(1)
    elif args.command == "database-clean":
        try:
            database_clean(args.name, args.dbname)
        except Exception as e:
            print(e)
            sys.exit(1)
    elif args.command == "database-dump":
        try:
            database_dump(args.name, args.dbname)
        except Exception as e:
            print(e)
            sys.exit(1)
    elif args.command == "database-restore":
        try:
            database_restore(args.name, args.dbname, args.file)
        except Exception as e:
            print(e)
            sys.exit(1)
    # Ici tu pourras ajouter d'autres commandes plus tard

if __name__ == "__main__":
    main()
