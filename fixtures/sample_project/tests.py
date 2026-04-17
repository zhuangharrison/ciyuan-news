"""Test utilities."""


def test_handler(func):
    try:
        func()
        return True
    except Exception:
        return False


def assert_ok(value, expected=True):
    assert value == expected


def run_tests(test_list):
    results = []
    for test in test_list:
        results.append(test_handler(test))
    return results
