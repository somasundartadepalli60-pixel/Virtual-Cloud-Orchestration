import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_pack_hosts_16(self):
        allocation = place([True] * 16, 61, 4, 'pack')
        self.assertEqual(allocation, [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1])
        self.assertEqual(sum(allocation), 61)
        self.assertEqual(allocation[-1], 1)

