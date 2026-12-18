import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_12(self):
        r = simulate({'hosts': 12, 'slots': 4, 'replicas': 24, 'ticks': 6, 'demand': 120, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 12)
            else:
                self.assertEqual(row['running'], 24)
                self.assertEqual(row['served'], 120)
                self.assertEqual(row['healthy'], [True] * 12)
        self.assertEqual(r['availability'], 50.0)

