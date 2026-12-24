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
