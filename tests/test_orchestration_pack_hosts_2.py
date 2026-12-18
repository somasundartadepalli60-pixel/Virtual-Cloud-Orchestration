import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_pack_hosts_2(self):
        allocation = place([True] * 2, 5, 4, 'pack')
        self.assertEqual(allocation, [4, 1])
        self.assertEqual(sum(allocation), 5)
        self.assertEqual(allocation[-1], 1)

