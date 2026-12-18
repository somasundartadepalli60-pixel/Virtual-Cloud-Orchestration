import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_replicas_fractional(self):
        with self.assertRaises(ValueError):
            validate({'replicas': 1.5})

