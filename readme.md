# Gestionnaire de bases de données

Ce projet permet de gérer des connexions, bases de données, utilisateurs et droits pour PostgreSQL et MySQL à partir d'une interface en ligne de commande.

## Fonctionnalités principales

- Gestion des connexions enregistrées dans `config.json`
- Création et suppression de bases de données (PostgreSQL)
- Sauvegarde et restauration de bases de données (PostgreSQL & MySQL)
- Liste des tables et informations détaillées sur une table
- Création et gestion des utilisateurs
- Attribution de rôles et permissions (par base, table, schéma)
- Export/import de structures
- Migration MySQL → PostgreSQL (à venir)
- Journalisation des opérations (à venir)

## Utilisation

### Lister les connexions

```bash
python dbmanager.py list-connections
```

### Sauvegarder une base PostgreSQL ou MySQL

```bash
python dbmanager.py backup <connexion>
```

### Restaurer une base PostgreSQL ou MySQL

```bash
python dbmanager.py restore <connexion> <fichier>
```

### Lister les tables

```bash
python dbmanager.py list-tables <connexion>
```

### Infos sur une table

```bash
python dbmanager.py table-info <connexion> <table>
```

### Créer un utilisateur

```bash
python dbmanager.py create-user <connexion> <user> <password>
```

### Accorder des droits

```bash
python dbmanager.py grant <connexion> <user> <privs> [--database DB] [--schema SCHEMA]
```

### Créer une base PostgreSQL

```bash
python dbmanager.py create-db <connexion>
```

### Supprimer une base PostgreSQL

```bash
python dbmanager.py drop-db <connexion>
```

## Configuration

Le fichier `config.json` doit contenir la liste des connexions, par exemple :

```json
{
    "connections": [
        {
            "name": "kwiza_local",
            "type": "postgres",
            "host": "localhost",
            "port": 5434,
            "user": "kwiza",
            "password": "kwiza",
            "database": "kwiza"
        },
        ...
    ]
}
```

## À venir

- Migration MySQL → PostgreSQL
- Journalisation des opérations
- Export/import CSV
- Copie de données entre bases
- Affichage de l’état des bases (taille, objets, espace disque)

## Dépendances

- Python 3.8+
- Modules : mysql-connector-python, rich, docker, etc.

## Licence

MIT
