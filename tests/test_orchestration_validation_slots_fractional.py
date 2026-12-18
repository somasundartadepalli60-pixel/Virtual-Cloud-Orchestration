import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_slots_fractional(self):
        with self.assertRaises(ValueError):
            validate({'slots': 1.5})

