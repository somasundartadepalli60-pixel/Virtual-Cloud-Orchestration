import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_6(self):
        r = simulate({'hosts': 6, 'slots': 4, 'replicas': 12, 'ticks': 6, 'demand': 60, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 6)
            else:
                self.assertEqual(row['running'], 12)
                self.assertEqual(row['served'], 60)
                self.assertEqual(row['healthy'], [True] * 6)
        self.assertEqual(r['availability'], 50.0)

