from rich.console import Console

console = Console()

def grant_privileges(self, username: str, privileges: set, database: str = None, schema: str = 'public'):
    """
    Accorde des privilèges à un utilisateur sur une base de données
    """
    db = database or self.database
    schema_privs = self._validate_privileges(privileges, 'schema')
    table_privs = self._validate_privileges(privileges, 'table')
    sequence_privs = self._validate_privileges(privileges, 'sequence')
    function_privs = self._validate_privileges(privileges, 'function')
    console.print(f"🔑 Attribution des privilèges à {username} sur {db}.{schema}...")
    if schema_privs:
        self._run_psql(f"""
            GRANT {', '.join(schema_privs)} ON SCHEMA {schema} TO "{username}";
        """, database=db)
    if table_privs:
        self._run_psql(f"""
            GRANT {', '.join(table_privs)} ON ALL TABLES IN SCHEMA {schema} TO "{username}";
        """, database=db)
    if sequence_privs:
        self._run_psql(f"""
            GRANT {', '.join(sequence_privs)} ON ALL SEQUENCES IN SCHEMA {schema} TO "{username}";
        """, database=db)
    if function_privs:
        self._run_psql(f"""
            GRANT {', '.join(function_privs)} ON ALL FUNCTIONS IN SCHEMA {schema} TO "{username}";
        """, database=db)
    if table_privs:
        self._run_psql(f"""
            ALTER DEFAULT PRIVILEGES IN SCHEMA {schema}
            GRANT {', '.join(table_privs)} ON TABLES TO "{username}";
        """, database=db)
    if sequence_privs:
        self._run_psql(f"""
            ALTER DEFAULT PRIVILEGES IN SCHEMA {schema}
            GRANT {', '.join(sequence_privs)} ON SEQUENCES TO "{username}";
        """, database=db)
    if function_privs:
        self._run_psql(f"""
            ALTER DEFAULT PRIVILEGES IN SCHEMA {schema}
            GRANT {', '.join(function_privs)} ON FUNCTIONS TO "{username}";
        """, database=db)

