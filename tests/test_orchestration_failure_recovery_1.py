import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_1(self):
        r = simulate({'hosts': 1, 'slots': 4, 'replicas': 2, 'ticks': 6, 'demand': 10, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 1)
            else:
                self.assertEqual(row['running'], 2)
                self.assertEqual(row['served'], 10)
                self.assertEqual(row['healthy'], [True] * 1)
        self.assertEqual(r['availability'], 50.0)

