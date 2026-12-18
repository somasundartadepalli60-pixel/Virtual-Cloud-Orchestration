import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_13(self):
        r = simulate({'hosts': 13, 'slots': 4, 'replicas': 26, 'ticks': 6, 'demand': 130, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 13)
            else:
                self.assertEqual(row['running'], 26)
                self.assertEqual(row['served'], 130)
                self.assertEqual(row['healthy'], [True] * 13)
        self.assertEqual(r['availability'], 50.0)

