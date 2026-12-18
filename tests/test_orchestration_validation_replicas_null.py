import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_validation_replicas_null(self):
        with self.assertRaises(ValueError):
            validate({'replicas': None})

