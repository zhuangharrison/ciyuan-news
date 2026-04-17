"""Session management module."""

_sessions = {}


def create_session(user_id):
    session_id = f"sess_{user_id}"
    _sessions[session_id] = {"user_id": user_id}
    return session_id


def destroy_session(session_id):
    if session_id in _sessions:
        del _sessions[session_id]
        return True
    return False


def session_handler(request):
    user_id = request.get("user_id")
    return create_session(user_id)
