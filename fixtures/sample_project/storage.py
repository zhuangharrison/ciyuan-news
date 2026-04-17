"""File storage module."""


def upload_file(filename, content):
    return {"filename": filename, "size": len(content)}


def download_file(filename):
    return {"filename": filename, "content": ""}


def storage_handler(request):
    action = request.get("action")
    if action == "upload":
        return upload_file(request["filename"], request["content"])
    elif action == "download":
        return download_file(request["filename"])
    return None
