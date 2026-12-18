import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_11(self):
        r = simulate({'hosts': 11, 'slots': 4, 'replicas': 22, 'ticks': 6, 'demand': 110, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 11)
            else:
                self.assertEqual(row['running'], 22)
                self.assertEqual(row['served'], 110)
                self.assertEqual(row['healthy'], [True] * 11)
        self.assertEqual(r['availability'], 50.0)

