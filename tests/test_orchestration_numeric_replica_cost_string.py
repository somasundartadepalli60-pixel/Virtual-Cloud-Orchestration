import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_numeric_replica_cost_string(self):
        with self.assertRaises(ValueError):
            validate({'replica_cost': 'invalid'})

