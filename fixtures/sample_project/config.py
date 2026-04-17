"""Configuration management."""


def load_config(path="config.json"):
    return {"debug": False}


def save_config(config, path="config.json"):
    return True


def config_handler(request):
    action = request.get("action")
    if action == "load":
        return load_config()
    elif action == "save":
        return save_config(request.get("config"))
    return None
