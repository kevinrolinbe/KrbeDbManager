import sys
from mysql_manager_init import MySQLManager

def main():
    """Point d'entrée principal"""
    if len(sys.argv) < 3:
        print("Usage: mysql_main.py <connection_name> <command> [args...]")
        sys.exit(1)
    connection_name = sys.argv[1]
    command = sys.argv[2]
    args = sys.argv[3:]
    try:
        manager = MySQLManager(connection_name)
        if command == "list-tables":
            manager.list_tables()
        elif command == "backup":
            manager.backup()
        elif command == "restore":
            if not args:
                print("Usage: mysql_main.py <connection_name> restore <dump_file>")
                sys.exit(1)
            manager.restore(args[0])
        elif command == "create-user":
            if len(args) < 2:
                print("Usage: mysql_main.py <connection_name> create-user <username> <password>")
                sys.exit(1)
            manager.create_user(args[0], args[1])
        elif command == "grant":
            if len(args) < 2:
                print("Usage: mysql_main.py <connection_name> grant <username> <privileges> [database] [schema]")
                sys.exit(1)
            database = args[2] if len(args) > 2 else None
            schema = args[3] if len(args) > 3 else "*"
            manager.grant_privileges(args[0], args[1], database, schema)
        elif command == "list-privs":
            if not args:
                print("Usage: mysql_main.py <connection_name> list-privs <username>")
                sys.exit(1)
            manager.list_user_privileges(args[0])
        elif command == "table-info":
            if not args:
                print("Usage: mysql_main.py <connection_name> table-info <table_name>")
                sys.exit(1)
            manager.table_info(args[0])
        else:
            print(f"Commande inconnue: {command}")
            sys.exit(1)
    except Exception as e:
        print(f"Erreur: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

