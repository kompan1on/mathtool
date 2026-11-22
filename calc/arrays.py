import random


MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def check_count(count):
    """Проверяет количество элементов."""

    if count < 1 or count > MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")


def check_values(values):
    """Проверяет количество и диапазон элементов."""

    if len(values) < 1 or len(values) > MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")

    for value in values:
        if value < MIN_VALUE or value > MAX_VALUE:
            raise ValueError(
                f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}"
            )


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создаёт список случайных целых чисел."""

    check_count(count)

    if low < MIN_VALUE or low > MAX_VALUE:
        raise ValueError(
            f"минимальное значение вне диапазона {MIN_VALUE}..{MAX_VALUE}"
        )

    if high < MIN_VALUE or high > MAX_VALUE:
        raise ValueError(
            f"максимальное значение вне диапазона {MIN_VALUE}..{MAX_VALUE}"
        )

    if low > high:
        raise ValueError("минимальное значение больше максимального")

    random.seed(seed)

    values = []

    for _ in range(count):
        values.append(random.randint(low, high))

    return values


def binary_search(values, value):
    """Выполняет двоичный поиск значения."""

    left = 0
    right = len(values) - 1

    while left <= right:
        middle = (left + right) // 2

        if values[middle] == value:
            return middle

        if values[middle] < value:
            left = middle + 1
        else:
            right = middle - 1

    return None