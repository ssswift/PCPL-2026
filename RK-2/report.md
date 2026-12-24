# РУБЕЖНЫЙ КОНТРОЛЬ 2

МГТУ им. Н.Э. Баумана · Факультет ИУ · Кафедра ИУ5

Дисциплина «Парадигмы и конструкции языков программирования»

Стрижов Т.В. · ИУ5-34Б · 2026

[Отчёт с титульным листом](report.pdf) · [Исходный макет](report.html)

## Модульное тестирование запросов А–Е

Вариант 22. Библиотека и язык программирования


### Цель работы

Подготовить решение РК1 к модульному тестированию и разработать три теста средствами unittest. Для каждой группы запросов проверить варианты от А до Е.


### Рефакторинг

Функция queries получает букву и три коллекции через параметры. Словарь titles связывает идентификаторы библиотек с названиями. При импорте модуля демонстрационный код не запускается.


### Подготовка тестов

В тестовом наборе два языка, три библиотеки и четыре связи. Идентификаторы 8, 2 и 4 отличаются от индексов записей. Метод assertEqual сравнивает фактический ответ с ожидаемым, включая порядок в списках.


### 1. Основной язык

Тест test_primary проверяет сортировку, отбор по начальной букве, окончанию «ов» и слову «язык».


### 2. Агрегирование

Для языка «Альфа» значения 2 и 5 дают сумму 7, минимум 2, максимум 5 и среднее 3,5. Тест test_aggregate проверяет также число библиотек и округление.


### 3. Связь многие ко многим

Библиотека «Цветов» поддерживает оба языка. Тест test_bindings проверяет наличие двух связей и порядок пар после сортировки.


## Классы и данные (catalog.py)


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

## Запросы и запуск программы (main.py)


```python
import sys
from catalog import languages, libraries, bindings


def queries(letter, languages, libraries, bindings):
    names = {l.id: l.name for l in languages}
    titles = {x.id: x.name for x in libraries}
    direct = [(x.name, names[x.language_id]) for x in libraries]
    many = [(titles[b.library_id], names[b.language_id]) for b in bindings]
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
        for i, result in enumerate(queries(key, languages, libraries, bindings), 1):
            print(f"{key}{i}", result)
```

## Модульные тесты (test_queries.py)


```python
from unittest import TestCase
from main import queries
from catalog import Language, Library, Binding

a, b = "Альфа", "Язык Бета"
langs = [Language(7, b), Language(9, a)]
libs = [Library(8, "Цветов", 7, 7), Library(2, "Арка", 2, 9),
        Library(4, "Блок", 5, 9)]
links = [Binding(2, 7), Binding(8, 9), Binding(8, 7), Binding(4, 9)]


class Queries(TestCase):
    def check(self, index, expected):
        for letter, result in expected.items():
            with self.subTest(query=letter + str(index+1)):
                actual = queries(letter, langs, libs, links)
                self.assertEqual(actual[index], result)

    def test_primary(self):
        self.check(0, {
            "А": [("Арка", a), ("Блок", a), ("Цветов", b)],
            "Б": [("Арка", a), ("Блок", a), ("Цветов", b)],
            "В": [("Арка", a)], "Г": {a: ["Арка", "Блок"]},
            "Д": [("Цветов", b)], "Е": {b: ["Цветов"]},
        })

    def test_aggregate(self):
        self.check(1, {
            "А": [(b, 7), (a, 7)], "Б": [(a, 2), (b, 1)],
            "В": [(b, 7), (a, 2)], "Г": [(b, 7), (a, 5)],
            "Д": [(b, 7), (a, 3.5)], "Е": [(b, 7), (a, 3.5)],
        })

    def test_bindings(self):
        self.check(2, {
            "А": {b: ["Арка", "Цветов"]}, "Б": {"Цветов": [a, b]},
            "В": [("Арка", b), ("Блок", a), ("Цветов", a), ("Цветов", b)],
            "Г": [("Цветов", a), ("Блок", a), ("Арка", b), ("Цветов", b)],
            "Д": {a: ["Цветов", "Блок"]}, "Е": {"Арка": [b]},
        })
```

## Результаты выполнения программы и тестов


### python3 main.py Е


```console
Е1 {'Язык Python': ['Графов', 'Аналитика'], 'Язык Rust': ['Поток']}
Е2 [('Ada', 12.0), ('Язык Python', 11.5), ('Язык Rust', 6.0)]
Е3 {'Архив': ['Ada'], 'Аналитика': ['Язык Python']}
```

### python3 -m unittest -v


```console
test_aggregate (test_queries.Queries.test_aggregate) ... ok
test_bindings (test_queries.Queries.test_bindings) ... ok
test_primary (test_queries.Queries.test_primary) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

### Вывод

Три теста прошли все 18 проверок. Сравнение полного вывода программ РК1 и РК2 на одних и тех же данных не выявило различий.

