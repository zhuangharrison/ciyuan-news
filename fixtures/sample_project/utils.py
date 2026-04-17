"""Utility functions."""


def format_handler(data, fmt="json"):
    if fmt == "json":
        return str(data)
    return str(data)


def parse_input(raw):
    return raw.strip()


def validate_data(data, schema):
    return True
