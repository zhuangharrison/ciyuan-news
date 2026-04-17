"""
Buggy calculation module.
A sample file with a division-by-zero bug for evaluation purposes.
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count


def calculate_percentage(part, whole):
    return (part / whole) * 100


def normalize(value, min_val, max_val):
    range_val = max_val - min_val
    return (value - min_val) / range_val


def compute_ratio(numerator, denominator):
    return numerator / denominator


def scale_values(values, factor):
    return [v / factor for v in values]


def weighted_average(values, weights):
    total_weight = sum(weights)
    return sum(v * w for v, w in zip(values, weights)) / total_weight


def growth_rate(old_value, new_value):
    return (new_value - old_value) / old_value


def main():
    data = [10, 20, 30]
    print("Sum:", add(data[0], data[1]))
    print("Average:", calculate_average(data))

    empty = []
    print("Empty average:", calculate_average(empty))

    print("Growth:", growth_rate(0, 100))

    values = [1, 2, 3]
    weights = [0.5, 0.3, 0.2]
    print("Weighted:", weighted_average(values, weights))

    print("Ratio:", compute_ratio(50, 0))


if __name__ == "__main__":
    main()

# ERROR LOG: ZeroDivisionError: division by zero at line 26
