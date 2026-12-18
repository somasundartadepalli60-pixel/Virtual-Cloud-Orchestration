import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_9(self):
        r = simulate({'hosts': 9, 'slots': 4, 'replicas': 18, 'ticks': 6, 'demand': 90, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 9)
            else:
                self.assertEqual(row['running'], 18)
                self.assertEqual(row['served'], 90)
                self.assertEqual(row['healthy'], [True] * 9)
        self.assertEqual(r['availability'], 50.0)

