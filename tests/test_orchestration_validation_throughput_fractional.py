import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_throughput_fractional(self):
        with self.assertRaises(ValueError):
            validate({'throughput': 1.5})

