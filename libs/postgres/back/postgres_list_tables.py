from rich.console import Console

console = Console()

def list_tables(self) -> list:
    """Liste toutes les tables de la base"""
    return self._run_psql("""
        SELECT tablename
        FROM pg_tables
        WHERE schemaname = 'public'
        ORDER BY tablename;
    """).split('\n')

