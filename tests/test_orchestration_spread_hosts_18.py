import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_spread_hosts_18(self):
        allocation = place([True] * 18, 37, 4, 'spread')
        self.assertEqual(allocation, [3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])
        self.assertEqual(sum(allocation), 37)
        self.assertLessEqual(max(allocation) - min(allocation), 1)

