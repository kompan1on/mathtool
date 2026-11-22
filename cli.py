import argparse
from calc import series
from calc import integration
from calc import arrays
from calc import sorting
def build_parser():
    parser=argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool - расчеты над уравнениями и числовыми последовательностями",
        allow_abbrev=False)

    commands = parser.add_subparsers(dest="command", title="команды")

    p = commands.add_parser("solve", allow_abbrev=False, help="Решение квадратного уравнения")
    p.add_argument("-a", type=int, help="Коэфициент А (целое, по модулю не более 10000)")
    p.add_argument("-b", type=int, help="Коэфициент B (целое, по модулю не более 10000)")
    p.add_argument("-c", type=int, help="Коэфициент C (целое, по модулю не более 10000)")

    p = commands.add_parser("stats", allow_abbrev=False, help="Показатели последовательности")
    p.add_argument("--input", help="Файл с числами")

    p = commands.add_parser("series", allow_abbrev=False, help="Сумма ряда")
    p.add_argument("--func", required=True, choices=sorted(series.FORMULAS), help="Какой ряд суммировать")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="Сколько слагаемых сложить")
    group.add_argument("--eps", type=float, help="Точность: до слагаемого меньше eps")

    p = commands.add_parser("integrate", allow_abbrev=False, help="Интеграл методом левых прямоугольников")
    p.add_argument("--func", required=True, choices=sorted(integration.FUNCTIONS), help="Какую функцию интегрировать")
    p.add_argument("--from", dest="start", type=float, required=True, help="Нижний предел")
    p.add_argument("--to", dest="end", type=float, required=True, help="Верхний предел (выше нижнего)")
    p.add_argument("--steps", type=int, required=True, help="Число прямоугольников (1...100000)")

    p = commands.add_parser("fill", allow_abbrev=False, help="Создание случайного массива")
    p.add_argument("-c", "--count", type=int, required=True, help="Количество элементов")
    p.add_argument("--min", type=int, default=arrays.MIN_VALUE, help="Минимальное значение")
    p.add_argument("--max", type=int, default=arrays.MAX_VALUE, help="Максимальное значение")
    p.add_argument("--seed", type=int, help="Начальное значение генератора")
    p.add_argument("-o", "--output", help="Файл для массива")

    p = commands.add_parser("sort", allow_abbrev=False, help="Сортировка массива")
    p.add_argument("-m", "--method", required=True, choices=sorted(sorting.METHODS), help="Метод сортировки")
    p.add_argument("--order", choices=["asc", "desc"], default="asc", help="Направление сортировки")
    p.add_argument("-i", "--input", help="Файл с массивом")
    p.add_argument("-o", "--output", help="Файл для отсортированного массива")

    p = commands.add_parser("search", allow_abbrev=False, help="Двоичный поиск")
    p.add_argument("-v", "--value", type=int, required=True, help="Искомое значение")
    p.add_argument("-i", "--input", help="Файл с массивом")

    return parser
