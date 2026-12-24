# ЛАБОРАТОРНАЯ РАБОТА № 5

МГТУ им. Н.Э. Баумана · Факультет ИУ · Кафедра ИУ5

Дисциплина «Парадигмы и конструкции языков программирования»

Стрижов Т.В. · ИУ5-34Б · 2026

[Отчёт с титульным листом](report.pdf) · [Исходный макет](report.html)

## Модульное тестирование в Python


### Задание

Выделить логику отбора вакансий из ЛР3, проверить её средствами unittest и Behave. Подменить случайный генератор с помощью Mock, чтобы проверка зарплаты давала воспроизводимый результат.


### Отбор вакансий · jobs.py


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
Функция programmers принимает записи непосредственно. Для каждой профессии сохраняется первое написание. Функция offers принимает генератор суммы как параметр.


## Модульные тесты · test_jobs.py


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

### Проверка вызовов

Для двух записей подходит одна вакансия. Проверка assert_called_once_with подтверждает, что генератор вызывался один раз с границами 100 000 и 200 000.


## Сценарии · jobs.feature


```python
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

### Шаги сценариев · jobs_steps.py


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

### Зависимость · requirements.txt


```python
behave==1.2.6
```

## Результаты тестирования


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

```console
$ python -m behave
1 feature passed, 0 failed, 0 skipped
3 scenarios passed, 0 failed, 0 skipped
9 steps passed, 0 failed, 0 skipped, 0 undefined
```

### Вывод

Все четыре модульных теста и три сценария Behave прошли. Девять шагов выполнены без пропусков. Фильтр отличает отдельное слово «Программист» от формы «Программисты» и сохраняет составное название «Программист-стажёр».

