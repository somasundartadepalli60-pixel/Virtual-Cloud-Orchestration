import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_spread_hosts_2(self):
        allocation = place([True] * 2, 5, 4, 'spread')
        self.assertEqual(allocation, [3, 2])
        self.assertEqual(sum(allocation), 5)
        self.assertLessEqual(max(allocation) - min(allocation), 1)

