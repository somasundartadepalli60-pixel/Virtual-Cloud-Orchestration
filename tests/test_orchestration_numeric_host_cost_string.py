import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_numeric_host_cost_string(self):
        with self.assertRaises(ValueError):
            validate({'host_cost': 'invalid'})

