"""URL routing module."""

_routes = {}


def route_handler(path, method="GET"):
    key = f"{method}:{path}"
    return _routes.get(key)


def register_route(path, handler, method="GET"):
    key = f"{method}:{path}"
    _routes[key] = handler
    return True


def match_path(path):
    for key in _routes:
        if key.split(":")[1] == path:
            return _routes[key]
    return None
