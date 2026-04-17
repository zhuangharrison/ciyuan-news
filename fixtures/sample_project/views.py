"""View rendering module."""

_cache = {}


def render_handler(template, context=None):
    if context is None:
        context = {}
    return template.format(**context)


def template_loader(path):
    return "<html></html>"


def cache_view(key, content):
    _cache[key] = content
    return True
