import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_17(self):
        r = simulate({'hosts': 17, 'slots': 4, 'replicas': 34, 'ticks': 6, 'demand': 170, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 17)
            else:
                self.assertEqual(row['running'], 34)
                self.assertEqual(row['served'], 170)
                self.assertEqual(row['healthy'], [True] * 17)
        self.assertEqual(r['availability'], 50.0)

