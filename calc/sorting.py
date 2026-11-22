from calc.arrays import MIN_VALUE, MAX_VALUE


METHODS = {}


def not_in_order(a, b, descending):
    """Проверяет, нужно ли поменять два элемента местами."""

    if descending:
        return a < b

    return a > b


def bubble(values, descending=False):
    """Сортировка пузырьком."""

    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if not_in_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break


METHODS["bubble"] = bubble


def selection(values, descending=False):
    """Сортировка выбором."""

    n = len(values)

    for i in range(n - 1):
        best = i

        for j in range(i + 1, n):
            if not_in_order(values[best], values[j], descending):
                best = j

        values[i], values[best] = values[best], values[i]


METHODS["selection"] = selection


def insertion(values, descending=False):
    """Сортировка вставками."""

    n = len(values)

    for i in range(1, n):
        current = values[i]
        j = i

        while j > 0 and not_in_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1

        values[j] = current


METHODS["insertion"] = insertion


def counting(values, descending=False):
    """Сортировка подсчётом."""

    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)

    for value in values:
        counts[value - MIN_VALUE] += 1

    if descending:
        numbers = range(len(counts) - 1, -1, -1)
    else:
        numbers = range(len(counts))

    k = 0

    for number in numbers:
        for _ in range(counts[number]):
            values[k] = number + MIN_VALUE
            k += 1


METHODS["counting"] = counting