import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_16(self):
        r = simulate({'hosts': 16, 'slots': 4, 'replicas': 32, 'ticks': 6, 'demand': 160, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 16)
            else:
                self.assertEqual(row['running'], 32)
                self.assertEqual(row['served'], 160)
                self.assertEqual(row['healthy'], [True] * 16)
        self.assertEqual(r['availability'], 50.0)

