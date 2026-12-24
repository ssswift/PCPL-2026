# Лабораторная работа №1

МГТУ им. Н. Э. Баумана · Кафедра ИУ5

Парадигмы и конструкции языков программирования

**Биквадратное уравнение**

Стрижов Тимофей Владимирович · ИУ5-34Б · Москва, 2026

## Задание и способ решения

Решить Ax⁴ + Bx² + C = 0 тремя способами. Проверять аргументы командной строки и повторять запрос при ошибке. Замена t = x² сводит задачу к квадратному уравнению. Для t > 0 получаем два корня, для t = 0 один. Отрицательные значения исключаем. При A = 0 рассматриваем линейное уравнение относительно t.

## console.py

```python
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
```

## functional.py

```python
from math import sqrt, copysign
from console import run


def expand(values):
    return {s*sqrt(abs(t)) for t in values if t >= 0 for s in (1, -1)}


def solve(a, b, c):
    match a, b, c:
        case 0, 0, 0:
            return None, None
        case 0, 0, _:
            return None, set()
        case 0, _, _:
            return None, expand([-c/b])
        case _:
            match b*b - 4*a*c:
                case d if d < 0:
                    return d, set()
                case 0:
                    return 0, expand([-b/(2*a)])
                case d:
                    q = -(b + copysign(sqrt(d), b))/2
                    return d, expand((q/a, c/q))


if __name__ == "__main__":
    run(solve)
```

## oop.py

```python
from dataclasses import dataclass
from math import sqrt, copysign
from console import run


@dataclass
class Equation:
    a: float
    b: float
    c: float

    @property
    def discriminant(self):
        if self.a:
            return self.b**2 - 4*self.a*self.c

    def squares(self):
        d = self.discriminant
        if d is None:
            return [-self.c/self.b] if self.b else []
        if d < 0:
            return []
        if d == 0:
            return [-self.b/(2*self.a)]
        q = -(self.b + copysign(sqrt(d), self.b))/2
        return [q/self.a, self.c/q]

    def solve(self):
        if self.a == self.b == self.c == 0:
            return None, None
        roots = {s*sqrt(abs(t)) for t in self.squares()
                 if t >= 0 for s in (1, -1)}
        return self.discriminant, roots


if __name__ == "__main__":
    run(lambda a, b, c: Equation(a, b, c).solve())
```

## procedural.py

```python
from math import sqrt, copysign
from console import run


def solve(a, b, c):
    # Замена t = x². Для a = 0 остаётся линейное уравнение.
    if not a:
        if not b:
            return None, None if not c else set()
        d, values = None, [-c / b]
    else:
        d = b*b - 4*a*c
        if d < 0:
            return d, set()
        if d == 0:
            values = [-b / (2*a)]
        else:
            q = -0.5 * (b + copysign(sqrt(d), b))
            values = [q/a, c/q]
    roots = set()
    for t in values:
        if t >= 0:
            roots.update([sqrt(abs(t)), -sqrt(abs(t))])
    return d, roots


if __name__ == "__main__":
    run(solve)
```

## test_equation.py

```python
import unittest
from procedural import solve
from functional import solve as functional
from oop import Equation


class Cases(unittest.TestCase):
    def test_solvers(self):
        cases = [((1, -5, 4), {1, -1, 2, -2}), ((1, 0, 1), set()),
                 ((1, -2, 1), {-1, 1}), ((1, -4, 0), {-2, 0, 2}),
                 ((0, 1, -9), {-3, 3}), ((0, 0, 1), set()),
                 ((0, 0, 0), None), ((1, 2, 1), set()), ((1, 0, 0), {0})]
        for args, roots in cases:
            with self.subTest(args=args):
                for result in (solve(*args), functional(*args), Equation(*args).solve()):
                    self.assertEqual(result[1], roots)
```

## Результаты выполнения

```console
$ python3 procedural.py 1 -5 4
D = 9.0
Корни: -2.0 -1.0 1.0 2.0

$ python3 oop.py 1 0 1
D = -4.0
Нет действительных корней

$ python3 functional.py 1 -4 0
D = 16.0
Корни: -2.0 0.0 2.0

$ echo 1 | python3 procedural.py x -2 1
Ошибка ввода A. Введите конечное число.
A = D = 0.0
Корни: -1.0 1.0

$ python3 -m unittest
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
```
