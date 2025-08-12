import subprocess
import os
import mysql.connector

def mysql_database_dump(host, port, user, password, dbname, path=None):
    # Vérifier si mysqldump est disponible
    if subprocess.call(['which', 'mysqldump'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        print("mysqldump n'est pas installé dans le conteneur.")
        return

    # Vérifier si la base de données existe
    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password
    )
    cursor = conn.cursor()
    cursor.execute("SHOW DATABASES LIKE %s", (dbname,))
    if not cursor.fetchone():
        print(f"La base de données '{dbname}' n'existe pas.")
        return
    cursor.close()
    conn.close()

    import datetime
    dump_file = f"{path}/{dbname}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.sql"
    dump_path = os.path.join(os.getcwd(), dump_file)

    try:
        with open(dump_path, 'w') as f:
            result = subprocess.run([
                'mysqldump',
                f'-h{host}',
                f'-P{port}',
                f'-u{user}',
                f'-p{password}',
                dbname
            ], stdout=f, stderr=subprocess.PIPE, text=True)
        if result.returncode == 0:
            print(f"Dump de la base '{dbname}' réussi : {dump_path}")
        else:
            print(f"Erreur lors du dump : {result.stderr}")
    except Exception as e:
        print(f"Erreur lors de l'exécution de mysqldump : {e}")
