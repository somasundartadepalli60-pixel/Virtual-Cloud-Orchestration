import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_8(self):
        r = simulate({'hosts': 8, 'slots': 4, 'replicas': 16, 'ticks': 6, 'demand': 80, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 8)
            else:
                self.assertEqual(row['running'], 16)
                self.assertEqual(row['served'], 80)
                self.assertEqual(row['healthy'], [True] * 8)
        self.assertEqual(r['availability'], 50.0)

