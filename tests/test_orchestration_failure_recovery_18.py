import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_18(self):
        r = simulate({'hosts': 18, 'slots': 4, 'replicas': 36, 'ticks': 6, 'demand': 180, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 18)
            else:
                self.assertEqual(row['running'], 36)
                self.assertEqual(row['served'], 180)
                self.assertEqual(row['healthy'], [True] * 18)
        self.assertEqual(r['availability'], 50.0)

