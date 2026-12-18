import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_numeric_budget_boolean(self):
        with self.assertRaises(ValueError):
            validate({'budget': True})

