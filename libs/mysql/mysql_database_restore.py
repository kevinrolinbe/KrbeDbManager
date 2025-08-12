import subprocess
import os
import mysql.connector

def mysql_database_restore(host, port, user, password, dbname, file):
    """Restaure une base de données MySQL à partir d'un fichier dump."""
    # Vérifier si mysql est disponible
    if subprocess.call(['which', 'mysql'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        print("mysql n'est pas installé dans le conteneur.")
        return

    # Vérifier si le fichier de dump existe
    if not os.path.exists(file):
        print(f"Le fichier de dump {file} n'existe pas.")
        return

    # Préparer la commande de restauration avec redirection d'entrée
    cmd = [
        'mysql',
        f'--host={host}',
        f'--port={port}',
        f'--user={user}',
        f'--password={password}',
        dbname
    ]

    # Affichage de la progression basée sur la taille lue
    try:
        total_size = os.path.getsize(file)
        read_size = 0
        chunk_size = 1024 * 1024  # 1 Mo
        with open(file, 'rb') as sql_file:
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            while True:
                chunk = sql_file.read(chunk_size)
                if not chunk:
                    break
                proc.stdin.write(chunk)
                read_size += len(chunk)
                percent = (read_size / total_size) * 100
                print(f"Progression : {percent:.1f}% ({read_size // (1024*1024)} Mo / {total_size // (1024*1024)} Mo)", end='\r')
            proc.stdin.close()
            proc.wait()
            if proc.returncode == 0:
                print(f"\nRestauration de la base '{dbname}' réussie à partir du fichier {file}.")
            else:
                print(f"\nErreur lors de la restauration : code de retour {proc.returncode}")
    except Exception as e:
        print(f"Erreur lors de l'exécution de la commande mysql : {e}")