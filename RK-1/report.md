# РУБЕЖНЫЙ КОНТРОЛЬ 1

МГТУ им. Н.Э. Баумана · Факультет ИУ · Кафедра ИУ5

Дисциплина «Парадигмы и конструкции языков программирования»

Стрижов Т.В. · ИУ5-34Б · 2026

[Отчёт с титульным листом](report.pdf) · [Исходный макет](report.html)

## Вариант запросов А, Б, В, Г, Д, Е

Предметная область 22 — Библиотека и язык программирования


### Классы и связи

Класс Library хранит название библиотеки, число модулей и идентификатор основного языка. Класс Language описывает язык программирования. Записи Binding связывают библиотеки со всеми поддерживаемыми языками.

Поле language_id задаёт связь «один ко многим». Одна библиотека имеет один основной язык. Через Binding библиотека может поддерживать несколько языков, а каждый язык может использоваться в нескольких библиотеках.


### Тестовые данные

Для трёх языков созданы четыре библиотеки и пять связей. Основной язык библиотеки «Графов» — Python. Дополнительно она поддерживает Rust.


| Класс | Поля | Назначение |
|---|---|---|
| Library | id, name, modules, language_id | Библиотека, основной язык |
| Language | id, name | Язык программирования |
| Binding | library_id, language_id | Связь многие ко многим |

### Запросы

1. Для основного языка вывести пары или отобрать записи по началу и окончанию названия либо по слову «язык».

2. Для каждого языка вычислить сумму модулей (А), число библиотек (Б), минимум (В), максимум (Г), среднее (Д) или среднее с округлением до сотых (Е). Упорядочить группы по убыванию результата.

3. По таблице связей вывести все пары с сортировкой по библиотеке (В) или языку (Г). В остальных случаях сгруппировать результаты для выбранных языков (А, Д) или библиотек (Б, Е).


## Исходный код программы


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
Файл catalog.py содержит модели и учебные записи. Программа main.py выполняет все шесть наборов запросов или только наборы, указанные в командной строке.


## Исходный код программы (продолжение)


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

## Результаты выполнения программы

Фактический вывод команды python3 main.py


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

### Проверка результатов

Для Python число модулей равно 15 + 8 = 23, среднее — 11,5. В запросе Б3 для «Графов» получены два языка. Дополнительная связь с Rust не влияет на сумму по основному языку.


### Вывод

Для варианта 22 выполнены 18 запросов. Прямые связи используются для группировки, а промежуточная таблица позволяет получить все поддерживаемые языки.

