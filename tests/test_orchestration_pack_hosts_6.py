import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_pack_hosts_6(self):
        allocation = place([True] * 6, 21, 4, 'pack')
        self.assertEqual(allocation, [4, 4, 4, 4, 4, 1])
        self.assertEqual(sum(allocation), 21)
        self.assertEqual(allocation[-1], 1)

