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
