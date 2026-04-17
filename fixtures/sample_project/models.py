"""Data models."""


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


class Product:
    def __init__(self, title, price):
        self.title = title
        self.price = price


def model_handler(model_type, data):
    if model_type == "user":
        return User(**data)
    elif model_type == "product":
        return Product(**data)
    return None
