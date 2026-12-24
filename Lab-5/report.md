# Лабораторная работа №5

МГТУ им. Н. Э. Баумана · Кафедра ИУ5

Парадигмы и конструкции языков программирования

**Модульное тестирование в Python**

Стрижов Тимофей Владимирович · ИУ5-34Б · Москва, 2026

## Задание и способ решения

Отделить выбор вакансий из ЛР3 от чтения файла и вывода. Проверить обработку пропусков, регистра, порядка и зарплат. Mock заменяет случайный выбор фиксированной суммой. Три сценария Behave описывают наблюдаемое поведение фильтра.

## features/jobs.feature

```gherkin
Feature: Выбор вакансий
  Scenario: Сохранение регистра первой записи
    Given вакансии Программист, ПРОГРАММИСТ
    When выполнен отбор
    Then список равен Программист

  Scenario: Слово целиком
    Given вакансии Программисты, Инженер, Программист-стажёр
    When выполнен отбор
    Then список равен Программист-стажёр

  Scenario: Сортировка
    Given вакансии Программист Б, Программист А
    When выполнен отбор
    Then список равен Программист А, Программист Б
```

## features/steps/jobs_steps.py

```python
from behave import given, when, then
from jobs import programmers


@given("вакансии {titles}")
def load(context, titles):
    context.rows = [{"job-name": x} for x in titles.split(", ")]


@when("выполнен отбор")
def select(context):
    context.result = programmers(context.rows)


@then("список равен {expected}")
def check(context, expected):
    assert context.result == expected.split(", "), context.result
```

## jobs.py

```python
"""Выделенная из ЛР3 логика отбора вакансий без печати и ввода."""
import re
from random import randint


def programmers(rows):
    names = {}
    for row in rows:
        title = row.get("job-name")
        if title and re.match(r"программист\b", title, re.I):
            names.setdefault(title.casefold(), title)
    return [names[k] for k in sorted(names)]


def offers(rows, draw=randint):
    return [(job, draw(100000, 200000)) for job in programmers(rows)]
```

## test_jobs.py

```python
import unittest
from unittest.mock import Mock
from jobs import programmers, offers


class Jobs(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(programmers([{}, {"job-name": None}]), [])

    def test_first(self):
        rows = [{"job-name": s} for s in ("Программист", "ПРОГРАММИСТ")]
        self.assertEqual(programmers(rows), ["Программист"])

    def test_order(self):
        rows = [{"job-name": s} for s in ("Программист В", "Программист А")]
        self.assertEqual(programmers(rows), ["Программист А", "Программист В"])

    def test_salary(self):
        draw = Mock(return_value=125000)
        rows = [{"job-name": "Программист"}, {"job-name": "Юрист"}]
        self.assertEqual(offers(rows, draw), [("Программист", 125000)])
        draw.assert_called_once_with(100000, 200000)
```

## Результаты выполнения

```console
$ python3 -m unittest -v
test_first (test_jobs.Jobs.test_first) ... ok
test_missing (test_jobs.Jobs.test_missing) ... ok
test_order (test_jobs.Jobs.test_order) ... ok
test_salary (test_jobs.Jobs.test_salary) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

## Проверка сценариев

Запуск после установки зависимостей — python3 -m behave. На GitHub Actions проверены три сценария и девять шагов. Ошибок и пропущенных шагов нет.

## GitHub Actions · запуск 51606257877

```console
$ python -m behave
1 feature passed, 0 failed, 0 skipped
3 scenarios passed, 0 failed, 0 skipped
9 steps passed, 0 failed, 0 skipped, 0 undefined
```
