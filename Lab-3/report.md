# ЛАБОРАТОРНАЯ РАБОТА № 3

МГТУ им. Н.Э. Баумана · Факультет ИУ · Кафедра ИУ5

Дисциплина «Парадигмы и конструкции языков программирования»

Стрижов Т.В. · ИУ5-34Б · 2026

[Отчёт с титульным листом](report.pdf) · [Исходный макет](report.html)

## Функциональные возможности языка Python


### Задание

Реализовать генераторы, итератор, сортировку, декоратор и два контекстных менеджера. Применить их к списку вакансий в пакете lab_python_fp.


### 1. Генератор полей · field.py

При одном ключе генератор возвращает значения, при нескольких — словари. Пропущенные поля и None не выдаются, а нулевая цена сохраняется.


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

```console
$ python3 field.py
['A', 'B']
[{'name': 'A', 'cost': 0}, {'name': 'B'}]
```

## 2. Случайные числа · gen_random.py

Границы диапазона входят в множество возможных значений. Числа создаются при обходе генератора.


```python
from random import randint


def gen_random(num_count, begin, end):
    for _ in range(num_count):
        yield randint(begin, end)


if __name__ == "__main__":
    print(list(gen_random(5, 1, 3)))
```

```console
$ python3 gen_random.py
[2, 3, 3, 3, 3]
```

## 3. Итератор без повторений · unique.py

Множество seen хранит ключи сравнения. При ignore_case=True ключ строки вычисляется методом casefold, а результат сохраняет исходное написание.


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

```console
$ python3 unique.py
['A', 'a', 'B', 1]
['A', 'B', 1]
```

## 4. Сортировка по модулю · sort.py

Первый способ использует ключ abs и обратный порядок. Во втором случае знак ключа меняется внутри лямбда-функции.


```python
if __name__ == "__main__":
    data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]
    print(sorted(data, key=abs, reverse=True))
    print(sorted(data, key=lambda x: -abs(x)))
```

```console
$ python3 sort.py
[123, 100, -100, -30, 30, 4, -4, 1, -1, 0]
[123, 100, -100, -30, 30, 4, -4, 1, -1, 0]
```

### Проверка порядка

Числа −30 и 30 имеют одинаковый модуль. В обоих результатах −30 стоит раньше 30, как и в исходной последовательности. Это свойство устойчивой сортировки.


## 5. Декоратор · print_result.py

Обёртка выводит имя функции и форматирует результат в зависимости от типа. Вызывающая сторона получает исходный объект.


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

### Проверка декоратора

Проверка оператором is подтверждает, что декоратор возвращает тот же объект. Элементы списка печатаются по одному, а пары словаря разделяются знаком равенства.


## 6. Измерение времени · cm_timer.py

Первый таймер использует методы класса, второй — генератор и contextmanager. Блок finally обеспечивает вывод времени даже при исключении.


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

```console
$ python3 cm_timer.py
time: 0.055029
time: 0.055013
```

## 7. Обработка вакансий · process_data.py

Первая функция убирает повторы и сортирует профессии. Затем filter отбирает названия, map добавляет требование опыта, а zip связывает вакансии с зарплатами.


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

## Проверка обработки вакансий


### Пример входных данных · data_light.json


```python
[
  {
    "job-name": "Администратор на телефоне"
  },
  {
    "job-name": "Медицинская сестра"
  },
  {
    "job-name": "Охранник сутки-день-ночь-вахта"
  }
]
```

### Фрагмент вывода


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

### Вывод

Из 4 635 записей получено 2 266 уникальных названий. Восемь начинаются со слова «программист». Суммы от 100 000 до 200 000 рублей сгенерированы программой.

