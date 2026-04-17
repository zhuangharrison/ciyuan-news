"""Event system module."""

_listeners = {}


def emit_event(event_name, data=None):
    callbacks = _listeners.get(event_name, [])
    for cb in callbacks:
        cb(data)


def on_event(event_name, callback):
    if event_name not in _listeners:
        _listeners[event_name] = []
    _listeners[event_name].append(callback)


def event_handler(event):
    name = event.get("name")
    data = event.get("data")
    emit_event(name, data)
    return True
