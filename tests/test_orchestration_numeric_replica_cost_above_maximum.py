import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_numeric_replica_cost_above_maximum(self):
        with self.assertRaises(ValueError):
            validate({'replica_cost': 101})

