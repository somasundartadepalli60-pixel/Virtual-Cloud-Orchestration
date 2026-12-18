import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_ticks_null(self):
        with self.assertRaises(ValueError):
            validate({'ticks': None})

