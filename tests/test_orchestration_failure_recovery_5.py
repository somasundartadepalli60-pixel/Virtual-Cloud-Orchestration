import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_5(self):
        r = simulate({'hosts': 5, 'slots': 4, 'replicas': 10, 'ticks': 6, 'demand': 50, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 5)
            else:
                self.assertEqual(row['running'], 10)
                self.assertEqual(row['served'], 50)
                self.assertEqual(row['healthy'], [True] * 5)
        self.assertEqual(r['availability'], 50.0)

