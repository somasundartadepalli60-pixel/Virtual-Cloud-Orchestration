import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_seed_null(self):
        with self.assertRaises(ValueError):
            validate({'seed': None})

