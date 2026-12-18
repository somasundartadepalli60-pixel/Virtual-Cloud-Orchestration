import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_pack_hosts_7(self):
        allocation = place([True] * 7, 25, 4, 'pack')
        self.assertEqual(allocation, [4, 4, 4, 4, 4, 4, 1])
        self.assertEqual(sum(allocation), 25)
        self.assertEqual(allocation[-1], 1)

