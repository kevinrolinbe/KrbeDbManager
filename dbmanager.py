import argparse
import sys
from config_loader import ConfigLoader
from mysql.mysql_manager_init import MySQLManager
from postgres.postgres_manager_init import PostgresManager

def list_connections():
    config = ConfigLoader()
    connections = config.config.get('connections', [])
    if not connections:
        print("Aucune connexion trouvée dans la configuration.")
        return
    print("Connexions disponibles :")
    for conn in connections:
        print(f"- {conn['name']} ({conn['type']})")

def get_connection_type(connection_name):
    config = ConfigLoader()
    for conn in config.config.get('connections', []):
        if conn['name'] == connection_name:
            return conn['type']
    raise ValueError(f"Connexion '{connection_name}' non trouvée dans la configuration.")

def create_database(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        manager.create_database()
    else:
        print("Création de base MySQL non implémentée.")

def drop_database(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        manager.drop_database()
    else:
        print("Suppression de base MySQL non implémentée.")

def backup(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        manager.backup()
    else:
        manager = MySQLManager(args.connection)
        manager.backup()

def restore(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        manager.restore(args.file)
    else:
        manager = MySQLManager(args.connection)
        manager.restore(args.file)

def list_tables(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        tables = manager.list_tables()
        print("Tables :")
        for t in tables:
            print(f"- {t}")
    else:
        manager = MySQLManager(args.connection)
        manager.list_tables()

def table_info(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        info = manager.get_table_info(args.table)
        print(f"Colonnes :\n{info['columns']}")
        print(f"Indexes :\n{info['indexes']}")
        print(f"Contraintes :\n{info['constraints']}")
    else:
        manager = MySQLManager(args.connection)
        manager.table_info(args.table)

def create_user(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        manager.create_user(args.user, args.password)
    else:
        manager = MySQLManager(args.connection)
        manager.create_user(args.user, args.password)

def grant(args):
    db_type = get_connection_type(args.connection)
    if db_type == 'postgres':
        manager = PostgresManager(args.connection)
        privs = set(args.privs.split(','))
        manager.grant_privileges(args.user, privs, args.database, args.schema)
    else:
        manager = MySQLManager(args.connection)
        manager.grant_privileges(args.user, args.privs, args.database, args.schema)

def main():
    parser = argparse.ArgumentParser(description="Gestionnaire de bases de données multi-moteurs")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("list-connections", help="Lister les connexions disponibles")

    # Création/suppression de base
    create_db_parser = subparsers.add_parser("create-db", help="Créer une base de données")
    create_db_parser.add_argument("connection")
    create_db_parser.set_defaults(func=create_database)

    drop_db_parser = subparsers.add_parser("drop-db", help="Supprimer une base de données")
    drop_db_parser.add_argument("connection")
    drop_db_parser.set_defaults(func=drop_database)

    # Backup/restore
    backup_parser = subparsers.add_parser("backup", help="Sauvegarder une base de données")
    backup_parser.add_argument("connection")
    backup_parser.set_defaults(func=backup)

    restore_parser = subparsers.add_parser("restore", help="Restaurer une base de données")
    restore_parser.add_argument("connection")
    restore_parser.add_argument("file")
    restore_parser.set_defaults(func=restore)

    # Tables
    list_tables_parser = subparsers.add_parser("list-tables", help="Lister les tables")
    list_tables_parser.add_argument("connection")
    list_tables_parser.set_defaults(func=list_tables)

    table_info_parser = subparsers.add_parser("table-info", help="Infos sur une table")
    table_info_parser.add_argument("connection")
    table_info_parser.add_argument("table")
    table_info_parser.set_defaults(func=table_info)

    # Utilisateurs et droits
    create_user_parser = subparsers.add_parser("create-user", help="Créer un utilisateur")
    create_user_parser.add_argument("connection")
    create_user_parser.add_argument("user")
    create_user_parser.add_argument("password")
    create_user_parser.set_defaults(func=create_user)

    grant_parser = subparsers.add_parser("grant", help="Accorder des droits")
    grant_parser.add_argument("connection")
    grant_parser.add_argument("user")
    grant_parser.add_argument("privs")
    grant_parser.add_argument("--database", default=None)
    grant_parser.add_argument("--schema", default=None)
    grant_parser.set_defaults(func=grant)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    if args.command == "list-connections":
        list_connections()
    else:
        args.func(args)

if __name__ == "__main__":
    main()
