import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_spread_hosts_11(self):
        allocation = place([True] * 11, 23, 4, 'spread')
        self.assertEqual(allocation, [3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])
        self.assertEqual(sum(allocation), 23)
        self.assertLessEqual(max(allocation) - min(allocation), 1)

