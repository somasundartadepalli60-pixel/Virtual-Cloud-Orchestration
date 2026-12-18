import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_7(self):
        r = simulate({'hosts': 7, 'slots': 4, 'replicas': 14, 'ticks': 6, 'demand': 70, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 7)
            else:
                self.assertEqual(row['running'], 14)
                self.assertEqual(row['served'], 70)
                self.assertEqual(row['healthy'], [True] * 7)
        self.assertEqual(r['availability'], 50.0)

