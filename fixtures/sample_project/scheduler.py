"""Task scheduler module."""

_tasks = {}


def schedule_task(name, func, delay=0):
    _tasks[name] = {"func": func, "delay": delay}
    return True


def cancel_task(name):
    if name in _tasks:
        del _tasks[name]
        return True
    return False


def task_handler(task):
    name = task.get("name")
    func = task.get("func")
    return schedule_task(name, func)
