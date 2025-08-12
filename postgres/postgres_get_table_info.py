def get_table_info(self, table_name: str) -> dict:
    """Récupère les informations sur une table"""
    return {
        'columns': self._run_psql(f"""
            SELECT column_name, data_type, character_maximum_length
            FROM information_schema.columns
            WHERE table_name = '{table_name}'
            ORDER BY ordinal_position;
        """),
        'indexes': self._run_psql(f"""
            SELECT indexname, indexdef
            FROM pg_indexes
            WHERE tablename = '{table_name}';
        """),
        'constraints': self._run_psql(f"""
            SELECT conname, pg_get_constraintdef(oid)
            FROM pg_constraint
            WHERE conrelid = '{table_name}'::regclass;
        """)
    }

