import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_14(self):
        r = simulate({'hosts': 14, 'slots': 4, 'replicas': 28, 'ticks': 6, 'demand': 140, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 14)
            else:
                self.assertEqual(row['running'], 28)
                self.assertEqual(row['served'], 140)
                self.assertEqual(row['healthy'], [True] * 14)
        self.assertEqual(r['availability'], 50.0)

