# Рубежный контроль №1   /   Вариант 22

МГТУ им. Н. Э. Баумана · Кафедра ИУ5

Парадигмы и конструкции языков программирования

**Библиотека и язык программирования**

Стрижов Тимофей Владимирович · ИУ5-34Б · Москва, 2026

## Задание и способ решения

Вариант 22. Связать библиотеку с основным языком по внешнему ключу и с поддерживаемыми языками через таблицу Binding. Вывести для каждого набора первый запрос по основному языку, второй по группам и третий по поддерживаемым языкам.

## Запросы по вариантам

А — сортировка по языку, сумма модулей, языки со словом «язык».
Б — сортировка по библиотеке, число библиотек, окончание «ов».
В — библиотеки на «А», минимум, сортировка связей по библиотеке.
Г — языки на «А», максимум, сортировка связей по языку.
Д — окончание «ов», среднее, языки на «А».
Е — слово «язык», среднее до сотых, библиотеки на «А».
Числовые агрегаты отсортированы по убыванию. Для начальной буквы принимаются А и A.

## catalog.py

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Language:
    id: int
    name: str


@dataclass(frozen=True)
class Library:
    id: int
    name: str
    modules: int
    language_id: int


@dataclass(frozen=True)
class Binding:
    library_id: int
    language_id: int


# Учебные данные. Основной язык и поддерживаемые языки заданы отдельно.
languages = [Language(1, "Язык Python"), Language(2, "Ada"),
             Language(3, "Язык Rust")]
libraries = [Library(1, "Архив", 12, 2), Library(2, "Графов", 15, 1),
             Library(3, "Аналитика", 8, 1), Library(4, "Поток", 6, 3)]
bindings = [Binding(1, 2), Binding(2, 1), Binding(3, 1),
            Binding(4, 3), Binding(2, 3)]
```

## main.py

```python
import sys
from catalog import languages, libraries, bindings


def queries(letter):
    names = {l.id: l.name for l in languages}
    direct = [(x.name, names[x.language_id]) for x in libraries]
    many = [(x.name, names[b.language_id]) for b in bindings
            for x in libraries if x.id == b.library_id]
    groups = {l.name: [x.modules for x in libraries if x.language_id == l.id]
              for l in languages}

    def by_language(pairs, condition):
        return {name: [x for x, y in pairs if y == name]
                for name in groups if condition(name)}

    def by_library(condition):
        return {x.name: [y for k, y in many if k == x.name]
                for x in libraries if condition(x.name)}

    def stats(fn):
        rows = [(k, fn(v)) for k, v in groups.items() if v]
        return sorted(rows, key=lambda row: row[1], reverse=True)

    def starts(s):
        return s.casefold().startswith(("а", "a"))

    def word(s):
        return "язык" in s.casefold().split()

    def ends(s):
        return s.casefold().endswith("ов")

    def mean(v):
        return sum(v) / len(v)

    match letter:
        case "А":
            return sorted(direct, key=lambda p: p[1]), stats(sum), by_language(many, word)
        case "Б":
            return sorted(direct), stats(len), by_library(ends)
        case "В":
            return [p for p in direct if starts(p[0])], stats(min), sorted(many)
        case "Г":
            return by_language(direct, starts), stats(max), sorted(many, key=lambda p: p[1])
        case "Д":
            return [p for p in direct if ends(p[0])], stats(mean), by_language(many, starts)
        case "Е":
            return by_language(direct, word), stats(lambda v: round(mean(v), 2)), by_library(starts)
        case _:
            raise ValueError(letter)


if __name__ == "__main__":
    for key in sys.argv[1:] or "АБВГДЕ":
        for i, result in enumerate(queries(key), 1):
            print(f"{key}{i}", result)
```

## Результаты выполнения

```console
$ python3 main.py
А1 [('Архив', 'Ada'), ('Графов', 'Язык Python'), ('Аналитика', 'Язык Python'), ('Поток', 'Язык Rust')]
А2 [('Язык Python', 23), ('Ada', 12), ('Язык Rust', 6)]
А3 {'Язык Python': ['Графов', 'Аналитика'], 'Язык Rust': ['Поток', 'Графов']}
Б1 [('Аналитика', 'Язык Python'), ('Архив', 'Ada'), ('Графов', 'Язык Python'), ('Поток', 'Язык Rust')]
Б2 [('Язык Python', 2), ('Ada', 1), ('Язык Rust', 1)]
Б3 {'Графов': ['Язык Python', 'Язык Rust']}
В1 [('Архив', 'Ada'), ('Аналитика', 'Язык Python')]
В2 [('Ada', 12), ('Язык Python', 8), ('Язык Rust', 6)]
В3 [('Аналитика', 'Язык Python'), ('Архив', 'Ada'), ('Графов', 'Язык Python'), ('Графов', 'Язык Rust'), ('Поток', 'Язык Rust')]
Г1 {'Ada': ['Архив']}
Г2 [('Язык Python', 15), ('Ada', 12), ('Язык Rust', 6)]
Г3 [('Архив', 'Ada'), ('Графов', 'Язык Python'), ('Аналитика', 'Язык Python'), ('Поток', 'Язык Rust'), ('Графов', 'Язык Rust')]
Д1 [('Графов', 'Язык Python')]
Д2 [('Ada', 12.0), ('Язык Python', 11.5), ('Язык Rust', 6.0)]
Д3 {'Ada': ['Архив']}
Е1 {'Язык Python': ['Графов', 'Аналитика'], 'Язык Rust': ['Поток']}
Е2 [('Ada', 12.0), ('Язык Python', 11.5), ('Язык Rust', 6.0)]
Е3 {'Архив': ['Ada'], 'Аналитика': ['Язык Python']}
```
