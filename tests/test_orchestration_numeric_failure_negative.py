import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_numeric_failure_negative(self):
        with self.assertRaises(ValueError):
            validate({'failure': -1})

