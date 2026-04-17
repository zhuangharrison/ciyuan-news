"""Logging utilities."""


def log_info(message):
    print(f"[INFO] {message}")


def log_error(message):
    print(f"[ERROR] {message}")


def log_handler(level, message):
    if level == "info":
        log_info(message)
    elif level == "error":
        log_error(message)
