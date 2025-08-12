import sys
from rich.console import Console
from postgres_manager_init import PostgresManager
from postgres_restore_sql import restore_sql

console = Console()

def main():
    """Point d'entrée principal"""
    if len(sys.argv) < 3:
        console.print("[red]Usage: python pg_manager.py <connection> <command> [args...]")
        console.print("\nCommandes disponibles:")
        console.print("  create-db    Crée une nouvelle base de données")
        console.print("  drop-db      Supprime une base de données")
        console.print("  backup       Crée un dump de la base de données")
        console.print("  restore      Restaure un dump dans la base de données")
        console.print("  create-user  Crée un nouvel utilisateur")
        console.print("  drop-user    Supprime un utilisateur")
        console.print("  grant        Accorde des privilèges à un utilisateur")
        console.print("  revoke       Révoque des privilèges d'un utilisateur")
        console.print("  list-privs   Liste les privilèges d'un utilisateur")
        console.print("  list-tables  Liste toutes les tables")
        console.print("  table-info   Affiche les informations sur une table")
        console.print("  restore-sql  Restaure une sauvegarde SQL dans la base de données")
        sys.exit(1)
    connection = sys.argv[1]
    command = sys.argv[2]
    args = sys.argv[3:]
    try:
        if command == 'restore-sql':
            if len(args) < 1:
                console.print("[red]Usage: python pg_manager.py <connection> restore-sql <dump_file>")
                sys.exit(1)
            restore_sql(connection, args[0])
            return
        manager = PostgresManager(connection)
        if command == 'create-db':
            manager.create_database()
        elif command == 'drop-db':
            manager.drop_database()
        elif command == 'backup':
            manager.backup()
        elif command == 'restore':
            if len(args) < 1:
                console.print("[red]Usage: python pg_manager.py <connection> restore <dump_file>")
                sys.exit(1)
            manager.restore(args[0])
        elif command == 'create-user':
            if len(args) != 2:
                console.print("[red]Usage: python pg_manager.py <connection> create-user <username> <password>")
                sys.exit(1)
            manager.create_user(args[0], args[1])
        elif command == 'drop-user':
            if not args:
                console.print("[red]Usage: python pg_manager.py <connection> drop-user <username>")
                sys.exit(1)
            manager.drop_user(args[0])
        elif command == 'grant':
            if len(args) < 2:
                console.print("[red]Usage: python pg_manager.py <connection> grant <username> <privilege1,privilege2,...> [database] [schema]")
                sys.exit(1)
            privileges = set(args[1].split(','))
            database = args[2] if len(args) > 2 else None
            schema = args[3] if len(args) > 3 else 'public'
            manager.grant_privileges(args[0], privileges, database, schema)
        elif command == 'revoke':
            if len(args) < 2:
                console.print("[red]Usage: python pg_manager.py <connection> revoke <username> <privilege1,privilege2,...> [database] [schema]")
                sys.exit(1)
            privileges = set(args[1].split(','))
            database = args[2] if len(args) > 2 else None
            schema = args[3] if len(args) > 3 else 'public'
            manager.revoke_privileges(args[0], privileges, database, schema)
        elif command == 'list-privs':
            if not args:
                console.print("[red]Usage: python pg_manager.py <connection> list-privs <username> [database]")
                sys.exit(1)
            database = args[1] if len(args) > 1 else None
            privs = manager.list_user_privileges(args[0], database)
            console.print(f"\nPrivilèges de {args[0]}:")
            console.print("\nTables:")
            console.print(privs['tables'])
            console.print("\nSéquences:")
            console.print(privs['sequences'])
            console.print("\nFonctions:")
            console.print(privs['functions'])
            console.print("\nSchémas:")
            console.print(privs['schemas'])
        elif command == 'list-tables':
            tables = manager.list_tables()
            console.print("\nTables disponibles:")
            for table in tables:
                console.print(f"- {table}")
        elif command == 'table-info':
            if not args:
                console.print("[red]Usage: python pg_manager.py <connection> table-info <table_name>")
                sys.exit(1)
            info = manager.get_table_info(args[0])
            console.print(f"\nInformations sur la table {args[0]}:")
            console.print("\nColonnes:")
            console.print(info['columns'])
            console.print("\nIndexes:")
            console.print(info['indexes'])
            console.print("\nContraintes:")
            console.print(info['constraints'])
        else:
            console.print(f"[red]Commande inconnue: {command}")
            sys.exit(1)
    except Exception as e:
        console.print(f"[red]💥 Erreur: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()

