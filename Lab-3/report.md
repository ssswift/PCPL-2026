# Лабораторная работа №3

МГТУ им. Н. Э. Баумана · Кафедра ИУ5

Парадигмы и конструкции языков программирования

**Функциональные возможности Python**

Стрижов Тимофей Владимирович · ИУ5-34Б · Москва, 2026

## Задание и способ решения

Реализовать семь задач в пакете lab_python_fp. Обработать вакансии, сохранив первое написание каждого названия. Сравнение без учёта регистра даёт 2266 уникальных названий. Восемь начинаются со слова «программист». Зарплаты моделируются при каждом запуске.

## 1. Выбор полей с пропуском None  /  field.py

```python
def field(items, *args):
    if not args:
        raise ValueError("Укажите хотя бы один ключ")
    for item in items:
        data = {k: item[k] for k in args if item.get(k) is not None}
        if data:
            yield data[args[0]] if len(args) == 1 else data


if __name__ == "__main__":
    rows = [dict(name="A", cost=0), dict(name="B"), dict(cost=None)]
    print(list(field(rows, "name")))
    print(list(field(rows, "name", "cost")))
```

## Пример выполнения

```console
$ python3 field.py
['A', 'B']
[{'name': 'A', 'cost': 0}, {'name': 'B'}]
```

## 2. Случайные целые в замкнутом диапазоне  /  gen_random.py

```python
from random import randint


def gen_random(num_count, begin, end):
    for _ in range(num_count):
        yield randint(begin, end)


if __name__ == "__main__":
    print(list(gen_random(5, 1, 3)))
```

## Пример выполнения

```console
$ python3 gen_random.py
[2, 3, 3, 3, 3]
```

## 3. Удаление повторов с сохранением регистра  /  unique.py

```python
class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore = kwargs.get("ignore_case", False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for x in self.items:
            key = x.casefold() if self.ignore and isinstance(x, str) else x
            if key not in self.seen:
                self.seen.add(key)
                return x
        raise StopIteration


if __name__ == "__main__":
    data = ["A", "a", "B", "A", 1, 1]
    print(list(Unique(data)))
    print(list(Unique(iter(data), ignore_case=True)))
```

## Пример выполнения

```console
$ python3 unique.py
['A', 'a', 'B', 1]
['A', 'B', 1]
```

## 4. Два способа сортировки по модулю  /  sort.py

```python
if __name__ == "__main__":
    data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]
    print(sorted(data, key=abs, reverse=True))
    print(sorted(data, key=lambda x: -abs(x)))
```

## Пример выполнения

```console
$ python3 sort.py
[123, 100, -100, -30, 30, 4, -4, 1, -1, 0]
[123, 100, -100, -30, 30, 4, -4, 1, -1, 0]
```

## 5. Декоратор вывода результата  /  print_result.py

```python
from functools import wraps


def print_result(func):
    @wraps(func)
    def wrapped(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(result, dict):
            for key, value in result.items():
                print(key, "=", value)
        elif isinstance(result, list):
            for x in result:
                print(x)
        else:
            print(result)
        return result
    return wrapped


if __name__ == "__main__":
    @print_result
    def echo(value):
        return value

    for obj in [1, "iu5", {"a": 1, "b": 2}, [1, 2]]:
        assert echo(obj) is obj
```

## Пример выполнения

```console
$ python3 print_result.py
echo
1
echo
iu5
echo
a = 1
b = 2
echo
1
2
```

## 6. Два способа измерить время  /  cm_timer.py

```python
from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, *exc):
        print(f"time: {perf_counter()-self.start:.6f}")


@contextmanager
def cm_timer_2():
    start = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter()-start:.6f}")


if __name__ == "__main__":
    for timer in (cm_timer_1, cm_timer_2):
        with timer():
            sleep(0.05)
```

## Пример выполнения

```console
$ python3 cm_timer.py
time: 0.055029
time: 0.055013
```

## 7. Обработка вакансий и моделирование зарплат  /  process_data.py

```python
import json
import re
import sys
from pathlib import Path

if __package__:
    from .field import field
    from .gen_random import gen_random
    from .unique import Unique
    from .cm_timer import cm_timer_1
    from .print_result import print_result
else:
    from field import field
    from gen_random import gen_random
    from unique import Unique
    from cm_timer import cm_timer_1
    from print_result import print_result


@print_result
def f1(arg):
    return sorted(Unique(field(arg, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(arg):
    return list(filter(re.compile(r"программист\b", re.I).match, arg))


@print_result
def f3(arg):
    return list(map(lambda x: x + " с опытом Python", arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100000, 200000)
    return [f"{job}, зарплата {pay} руб." for job, pay in zip(arg, salaries)]


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("data_light.json")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    with cm_timer_1():
        f4(f3(f2(f1(data))))
```

## Пример выполнения

```console
$ python3 process_data.py
f1
1С программист
2-ой механик
3-ий механик
... (фрагмент) ...
f4
Программист с опытом Python, зарплата 193291 руб.
Программист / Senior Developer с опытом Python, зарплата 107019 руб.
Программист 1С с опытом Python, зарплата 163188 руб.
Программист C# с опытом Python, зарплата 177283 руб.
Программист С++ с опытом Python, зарплата 176098 руб.
Программист С++/С#/Java с опытом Python, зарплата 150652 руб.
Программист/ Junior Developer с опытом Python, зарплата 130590 руб.
Программист/ технический специалист с опытом Python, зарплата 191013 руб.
time: 0.002554
```
