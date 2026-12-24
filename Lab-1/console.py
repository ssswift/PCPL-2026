import math
import sys


def coefficient(index, name):
    raw = sys.argv[index] if index < len(sys.argv) else None
    while True:
        if raw is None:
            raw = input(f"{name} = ")
        try:
            value = float(raw)
            if math.isfinite(value):
                return value
        except ValueError:
            pass
        print(f"Ошибка ввода {name}. Введите конечное число.")
        raw = None


def run(solver):
    a, b, c = (coefficient(i, k) for i, k in enumerate("ABC", 1))
    d, roots = solver(a, b, c)
    print("D =", d if d is not None else "не применяется")
    if roots is None:
        print("Подходит любое действительное число")
    elif roots:
        print("Корни:", *sorted(roots))
    else:
        print("Нет действительных корней")
