"""Data validation module."""


def validate_handler(data, rules):
    for key, rule in rules.items():
        if key not in data:
            return False
    return True


def check_type(value, expected_type):
    return isinstance(value, expected_type)


def sanitize(input_string):
    return input_string.replace("<", "&lt;").replace(">", "&gt;")
