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
