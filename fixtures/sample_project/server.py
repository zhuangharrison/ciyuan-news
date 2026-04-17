"""HTTP server module."""


def start_server(host="0.0.0.0", port=8080):
    return f"http://{host}:{port}"


def stop_server():
    return True


def request_handler(request):
    method = request.get("method", "GET")
    path = request.get("path", "/")
    return {"status": 200, "body": ""}
