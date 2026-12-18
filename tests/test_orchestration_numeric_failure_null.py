import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_numeric_failure_null(self):
        with self.assertRaises(ValueError):
            validate({'failure': None})

