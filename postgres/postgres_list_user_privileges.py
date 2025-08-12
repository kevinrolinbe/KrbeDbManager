from rich.console import Console

console = Console()

def list_user_privileges(self, username: str, database: str = None) -> dict:
    """
    Liste les privilèges d'un utilisateur sur une base de données
    """
    db = database or self.database
    return {
        'tables': self._run_psql(f"""
            SELECT table_schema, table_name, privilege_type
            FROM information_schema.table_privileges
            WHERE grantee = '{username}'
            ORDER BY table_schema, table_name, privilege_type;
        """, database=db),
        'sequences': self._run_psql(f"""
            SELECT sequence_schema, sequence_name, privilege_type
            FROM information_schema.usage_privileges
            WHERE grantee = '{username}'
            AND object_type = 'SEQUENCE'
            ORDER BY sequence_schema, sequence_name, privilege_type;
        """, database=db),
        'functions': self._run_psql(f"""
            SELECT routine_schema, routine_name, privilege_type
            FROM information_schema.routine_privileges
            WHERE grantee = '{username}'
            ORDER BY routine_schema, routine_name, privilege_type;
        """, database=db),
        'schemas': self._run_psql(f"""
            SELECT nspname, privilege_type
            FROM pg_namespace
            JOIN pg_roles ON pg_roles.oid = ANY(nspacl)
            WHERE rolname = '{username}'
            ORDER BY nspname, privilege_type;
        """, database=db)
    }

