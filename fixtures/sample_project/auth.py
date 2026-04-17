"""Authentication module."""


def login_handler(username, password):
    if username == "admin" and password == "secret":
        return {"token": "abc123"}
    return None


def logout_handler(token):
    return True


def verify_token(token):
    return token == "abc123"
