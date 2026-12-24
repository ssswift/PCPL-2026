import unittest
from procedural import solve
from functional import solve as functional
from oop import Equation


class Cases(unittest.TestCase):
    def test_solvers(self):
        cases = [((1, -5, 4), {1, -1, 2, -2}), ((1, 0, 1), set()),
                 ((1, -2, 1), {-1, 1}), ((1, -4, 0), {-2, 0, 2}),
                 ((0, 1, -9), {-3, 3}), ((0, 0, 1), set()),
                 ((0, 0, 0), None), ((1, 2, 1), set()), ((1, 0, 0), {0})]
        for args, roots in cases:
            with self.subTest(args=args):
                for result in (solve(*args), functional(*args), Equation(*args).solve()):
                    self.assertEqual(result[1], roots)
