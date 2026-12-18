import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_hosts_below_minimum(self):
        with self.assertRaises(ValueError):
            validate({'hosts': 0})

