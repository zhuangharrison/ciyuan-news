"""Background task module."""

_queue = []


def run_task(task):
    return task()


def queue_task(task, priority=0):
    _queue.append({"task": task, "priority": priority})
    return len(_queue)


def background_handler(task):
    return queue_task(task)
