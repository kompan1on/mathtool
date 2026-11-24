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


def quick_part(values, left, right, descending):
    while left < right:
        pivot = values[(left + right) // 2]
        i = left
        j = right

        while i <= j:
            while not_in_order(pivot, values[i], descending):
                i += 1
            while not_in_order(values[j], pivot, descending):
                j -= 1

            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1

        # Меньшую часть сортируем рекурсивно, большую оставляем для цикла.
        if j - left < right - i:
            quick_part(values, left, j, descending)
            left = i
        else:
            quick_part(values, i, right, descending)
            right = j


def quick(values, descending=False):
    """Быстрая сортировка Хоара."""

    quick_part(values, 0, len(values) - 1, descending)


METHODS["quick"] = quick


def merge_part(values, left, right, descending):
    if left >= right:
        return

    middle = (left + right) // 2
    merge_part(values, left, middle, descending)
    merge_part(values, middle + 1, right, descending)

    result = []
    i = left
    j = middle + 1

    while i <= middle and j <= right:
        if not_in_order(values[i], values[j], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1

    result.extend(values[i:middle + 1])
    result.extend(values[j:right + 1])
    values[left:right + 1] = result


def merge(values, descending=False):
    """Сортировка слиянием."""

    merge_part(values, 0, len(values) - 1, descending)


METHODS["merge"] = merge


def sift(values, i, size, descending):
    while 2 * i + 1 < size:
        best = i
        left = 2 * i + 1
        right = left + 1

        if not_in_order(values[left], values[best], descending):
            best = left
        if right < size and not_in_order(values[right], values[best], descending):
            best = right

        if best == i:
            break
        values[i], values[best] = values[best], values[i]
        i = best


def heap(values, descending=False):
    """Пирамидальная сортировка."""

    n = len(values)

    for i in range(n // 2 - 1, -1, -1):
        sift(values, i, n, descending)

    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        sift(values, 0, end, descending)


METHODS["heap"] = heap
