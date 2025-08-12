VALID_PRIVILEGES = {
    'schema': {'USAGE', 'CREATE'},
    'table': {'SELECT', 'INSERT', 'UPDATE', 'DELETE', 'TRUNCATE', 'REFERENCES', 'TRIGGER'},
    'sequence': {'USAGE', 'SELECT', 'UPDATE'},
    'function': {'EXECUTE'},
    'database': {'CONNECT', 'CREATE', 'TEMPORARY'},
    'language': {'USAGE'},
    'type': {'USAGE'},
    'foreign_data_wrapper': {'USAGE'},
    'foreign_server': {'USAGE'},
    'tablespace': {'CREATE'}
}

def _validate_privileges(self, privileges: set, object_type: str) -> set:
    """
    Valide les privilèges pour un type d'objet donné
    """
    if object_type not in VALID_PRIVILEGES:
        raise ValueError(f"Type d'objet invalide: {object_type}")
    valid_privs = VALID_PRIVILEGES[object_type]
    invalid_privs = privileges - valid_privs
    if invalid_privs:
        raise ValueError(
            f"Privilèges invalides pour {object_type}: {invalid_privs}\n"
            f"Privilèges valides: {valid_privs}"
        )
    return privileges

