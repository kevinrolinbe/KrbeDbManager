from rich.console import Console

console = Console()

def clean_database(self):
    """Nettoie la base de données (supprime tous les objets)"""
    console.print(f"🧹 Nettoyage de la base {self.database}...")
    self._run_psql("""
        DO $$ DECLARE
            r RECORD;
        BEGIN
            -- Termine toutes les connexions actives
            FOR r IN (SELECT pid FROM pg_stat_activity WHERE datname = current_database() AND pid <> pg_backend_pid()) LOOP
                PERFORM pg_terminate_backend(r.pid);
            END LOOP;
            -- Supprime tous les objets
            FOR r IN (SELECT tablename FROM pg_tables WHERE schemaname = 'public') LOOP
                EXECUTE 'DROP TABLE IF EXISTS ' || quote_ident(r.tablename) || ' CASCADE';
            END LOOP;
            FOR r IN (SELECT sequence_name FROM information_schema.sequences WHERE sequence_schema = 'public') LOOP
                EXECUTE 'DROP SEQUENCE IF EXISTS ' || quote_ident(r.sequence_name) || ' CASCADE';
            END LOOP;
            FOR r IN (SELECT typname FROM pg_type WHERE typnamespace = (SELECT oid FROM pg_namespace WHERE nspname = 'public')) LOOP
                EXECUTE 'DROP TYPE IF EXISTS ' || quote_ident(r.typname) || ' CASCADE';
            END LOOP;
        END $$;
    ")

