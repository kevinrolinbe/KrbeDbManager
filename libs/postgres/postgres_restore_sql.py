import os
import sys
import subprocess
import docker
from config_loader import ConfigLoader
from rich.console import Console

console = Console()

def restore_sql(connection: str, dump_file: str):
    """Restaure une sauvegarde SQL dans la base de données PostgreSQL spécifiée"""
    config = ConfigLoader()
    db_config = config.get_connection(connection)
    if not db_config:
        console.print(f"[red]Connexion {connection} non trouvée")
        sys.exit(1)
    if not os.path.exists(dump_file):
        console.print(f"[red]Le fichier {dump_file} n'existe pas")
        sys.exit(1)
    console.print(f"🧹 Nettoyage de la base {db_config['database']}...")
    drop_cmd = [
        "psql",
        "-h", db_config['host'],
        "-p", str(db_config['port']),
        "-U", db_config['user'],
        "-d", db_config['database'],
        "-c", "DROP SCHEMA IF EXISTS public CASCADE; CREATE SCHEMA public;"
    ]
    env = {"PGPASSWORD": db_config['password']}
    drop_result = subprocess.run(drop_cmd, env=env, capture_output=True, text=True)
    console.print(f"[yellow]Résultat DROP/CREATE SCHEMA :[/yellow]\n[dim]{drop_result.stdout}[/dim]")
    if drop_result.returncode != 0:
        console.print(f"[red]Erreur lors du DROP/CREATE SCHEMA : {drop_result.stderr}[/red]")
        sys.exit(1)
    check_schema_cmd = [
        "psql",
        "-h", db_config['host'],
        "-p", str(db_config['port']),
        "-U", db_config['user'],
        "-d", db_config['database'],
        "-c", "SELECT schema_name FROM information_schema.schemata WHERE schema_name = 'public';"
    ]
    check_result = subprocess.run(check_schema_cmd, env=env, capture_output=True, text=True)
    console.print(f"[yellow]Vérification schéma public :[/yellow]\n[dim]{check_result.stdout}[/dim]")
    if 'public' not in check_result.stdout:
        console.print(f"[red]Le schéma public n'existe pas après tentative de création ! Abandon.[/red]")
        sys.exit(1)
    restore_cmd = [
        "psql",
        "-h", db_config['host'],
        "-p", str(db_config['port']),
        "-U", db_config['user'],
        "-d", db_config['database'],
        "-f", dump_file
    ]
    subprocess.run(restore_cmd, env=env)
    console.print("[green]Restauration terminée avec succès[/green]")

