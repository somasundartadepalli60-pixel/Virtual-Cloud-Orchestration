import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_seed_below_minimum(self):
        with self.assertRaises(ValueError):
            validate({'seed': -1})

