import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_pack_hosts_17(self):
        allocation = place([True] * 17, 65, 4, 'pack')
        self.assertEqual(allocation, [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1])
        self.assertEqual(sum(allocation), 65)
        self.assertEqual(allocation[-1], 1)

