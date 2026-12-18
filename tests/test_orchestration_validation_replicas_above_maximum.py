import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_replicas_above_maximum(self):
        with self.assertRaises(ValueError):
            validate({'replicas': 901})

