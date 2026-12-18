import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_numeric_budget_negative(self):
        with self.assertRaises(ValueError):
            validate({'budget': -1})

