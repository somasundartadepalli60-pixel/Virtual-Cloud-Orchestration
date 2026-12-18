import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_15(self):
        r = simulate({'hosts': 15, 'slots': 4, 'replicas': 30, 'ticks': 6, 'demand': 150, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 15)
            else:
                self.assertEqual(row['running'], 30)
                self.assertEqual(row['served'], 150)
                self.assertEqual(row['healthy'], [True] * 15)
        self.assertEqual(r['availability'], 50.0)

