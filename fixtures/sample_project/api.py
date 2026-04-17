"""API module with handlers."""


def index_handler(request):
    return {"status": "ok"}


def create_handler(request):
    data = request.get("data")
    return {"created": True}


def auth_middleware(request):
    token = request.get("token")
    if not token:
        return None
    return request
