"""Database connection module."""


def connect_db(host="localhost", port=5432):
    return {"connected": True}


def disconnect_db(connection):
    return True


def query_handler(sql, params=None):
    if params is None:
        params = []
    return {"rows": []}
