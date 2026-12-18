import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_20(self):
        r = simulate({'hosts': 20, 'slots': 4, 'replicas': 40, 'ticks': 6, 'demand': 200, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 20)
            else:
                self.assertEqual(row['running'], 40)
                self.assertEqual(row['served'], 200)
                self.assertEqual(row['healthy'], [True] * 20)
        self.assertEqual(r['availability'], 50.0)

