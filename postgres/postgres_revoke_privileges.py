from rich.console import Console

console = Console()

def revoke_privileges(self, username: str, privileges: set, database: str = None, schema: str = 'public'):
    """
    Révoque des privilèges d'un utilisateur sur une base de données
    """
    db = database or self.database
    schema_privs = self._validate_privileges(privileges, 'schema')
    table_privs = self._validate_privileges(privileges, 'table')
    sequence_privs = self._validate_privileges(privileges, 'sequence')
    function_privs = self._validate_privileges(privileges, 'function')
    console.print(f"🔒 Révocation des privilèges de {username} sur {db}.{schema}...")
    if schema_privs:
        self._run_psql(f"""
            REVOKE {', '.join(schema_privs)} ON SCHEMA {schema} FROM "{username}";
        """, database=db)
    if table_privs:
        self._run_psql(f"""
            REVOKE {', '.join(table_privs)} ON ALL TABLES IN SCHEMA {schema} FROM "{username}";
        """, database=db)
    if sequence_privs:
        self._run_psql(f"""
            REVOKE {', '.join(sequence_privs)} ON ALL SEQUENCES IN SCHEMA {schema} FROM "{username}";
        """, database=db)
    if function_privs:
        self._run_psql(f"""
            REVOKE {', '.join(function_privs)} ON ALL FUNCTIONS IN SCHEMA {schema} FROM "{username}";
        """, database=db)
    if table_privs:
        self._run_psql(f"""
            ALTER DEFAULT PRIVILEGES IN SCHEMA {schema}
            REVOKE {', '.join(table_privs)} ON TABLES FROM "{username}";
        """, database=db)
    if sequence_privs:
        self._run_psql(f"""
            ALTER DEFAULT PRIVILEGES IN SCHEMA {schema}
            REVOKE {', '.join(sequence_privs)} ON SEQUENCES FROM "{username}";
        """, database=db)
    if function_privs:
        self._run_psql(f"""
            ALTER DEFAULT PRIVILEGES IN SCHEMA {schema}
            REVOKE {', '.join(function_privs)} ON FUNCTIONS FROM "{username}";
        """, database=db)

