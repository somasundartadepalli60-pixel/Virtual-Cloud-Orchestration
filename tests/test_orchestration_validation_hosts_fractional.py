import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_hosts_fractional(self):
        with self.assertRaises(ValueError):
            validate({'hosts': 1.5})

