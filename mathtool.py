import sys
from calc import equation
from cli import build_parser
from calc import stats
from calc import series
from calc import integration
import time
from calc import arrays
from calc import sorting

def hand_solve(args):
    given = [args.a, args.b, args.c]
    mis = given.count(None)

    if mis == 3:
        try:
            a = int(input("Введите А: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("Коэффициент не является целым числом")
    elif mis == 0:
        a, b, c = args.a, args.b, args.c
    else:
        raise ValueError("Укажите или все три коэффициента, или ни одного")

    equation.solve_check({"A": a, "B": b, "C": c})
    kind, d, roots = equation.solve(a, b, c)
    print(f"Уравнение {kind}")
    if d is not None:
        print(f"Дискриминант: {d}")
    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")
    return 0

def read_num(source):

    values = []
    for line in source:
        for word in line.split():
            try:
                values.append(float(word))
            except ValueError:
                raise ValueError(f"{word} не является числом")
    return values

def read_array(path):
    """Читает массив из файла или с клавиатуры."""

    if path is not None:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except OSError:
            raise OSError(f"Файл {path} не открывается")
    else:
        print("Введите целые числа через пробел или запятую. Для завершения нажмите Enter на пустой строке.", file=sys.stderr, flush=True)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "":
                break
            lines.append(line)
        text = " ".join(lines)
    text = text.replace(",", " ")
    words = text.split()
    values = []
    for word in words:
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом")
    arrays.check_values(values)

    return values


def write_array(values, path):
    """Записывает массив в файл."""

    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(" ".join(str(x) for x in values) + "\n")
    except OSError:
        raise OSError(f"Файл {path} не записывается")

def hand_fill(args):
    """Создаёт и выводит или сохраняет случайный массив."""

    values = arrays.fill(
        args.count,
        args.min,
        args.max,
        args.seed
    )
    if args.output is None:
        print(" ".join(str(x) for x in values))
    else:
        write_array(values, args.output)
        print(f"Записано элементов: {len(values)} в файл {args.output}")

    return 0
def measure(name, function, parameters):
    """Измеряет время выполнения расчётной операции."""
    start = time.perf_counter()
    result = function(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result

def hand_sort(args):
    """Сортирует массив выбранным методом."""

    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"
    measure(
        f"sort ({args.method})",
        method,
        [values, descending]
    )

    if args.output is None:
        print(" ".join(str(x) for x in values))
        print("Массив отсортирован.")
    else:
        write_array(values, args.output)
        print(f"Записано элементов: {len(values)} в файл {args.output}")
        print("Массив отсортирован.")
    return 0

def hand_search(args):
    """Выполняет двоичный поиск в отсортированном массиве."""

    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"искомое значение по модулю больше {arrays.MAX_SEARCH}")
    values = read_array(args.input)
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError("массив не упорядочен по возрастанию")
    index = arrays.binary_search(values, args.value)

    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0

def hand_stats(args):
    if args.input is not None:
        try:
            with open(args.input, encoding="utf-8-sig") as handle:
                values = read_num(handle)
        except OSError:
            raise OSError(f"Файл {args.input} не открывается")
    else:
        values = read_num(sys.stdin)
    stats.stats_check(values)

    for lable, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{lable}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{lable}: {value:{form}}")
    return 0

def hand_series(args):
    series.check_params(args.terms, args.eps)
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        res = series.sum_terms(term, args.terms)
        count = args.terms
    else:
        res, count = series.sum_eps(term, args.eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {res:.4f}")
    return 0

def hand_integrate(args):
    integration.check_params(args.func, args.start, args.end, args.steps)
    f, formula, low, high, closed = integration.FUNCTIONS[args.func]
    res = integration.integrate(f, args.start, args.end, args.steps)

    print(formula)
    print(f"Значение интеграла: {res:.4f}")
    return 0

HANDLERS = {
   "solve": hand_solve,
   "stats": hand_stats,
   "series": hand_series,
   "integrate": hand_integrate,
   "fill": hand_fill,
   "sort": hand_sort,
   "search": hand_search
}
def main(argv):
    parser = build_parser()

    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
