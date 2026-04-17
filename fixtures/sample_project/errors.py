"""Error handling utilities."""


def error_handler(error):
    return {"type": "error", "message": str(error)}


def warning_handler(warning):
    return {"type": "warning", "message": str(warning)}


def format_error(error, include_traceback=False):
    return str(error)
