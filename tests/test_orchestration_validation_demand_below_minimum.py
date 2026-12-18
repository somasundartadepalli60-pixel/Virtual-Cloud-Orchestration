import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_demand_below_minimum(self):
        with self.assertRaises(ValueError):
            validate({'demand': -1})

