import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_spread_hosts_7(self):
        allocation = place([True] * 7, 15, 4, 'spread')
        self.assertEqual(allocation, [3, 2, 2, 2, 2, 2, 2])
        self.assertEqual(sum(allocation), 15)
        self.assertLessEqual(max(allocation) - min(allocation), 1)

