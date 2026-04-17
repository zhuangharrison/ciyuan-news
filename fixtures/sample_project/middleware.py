"""Middleware components."""


def cors_handler(request, response):
    response["headers"]["Access-Control-Allow-Origin"] = "*"
    return response


def rate_limit(request, limit=100):
    return True


def auth_handler(request):
    token = request.get("token")
    return token is not None
