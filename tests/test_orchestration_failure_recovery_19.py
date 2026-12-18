import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_19(self):
        r = simulate({'hosts': 19, 'slots': 4, 'replicas': 38, 'ticks': 6, 'demand': 190, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 19)
            else:
                self.assertEqual(row['running'], 38)
                self.assertEqual(row['served'], 190)
                self.assertEqual(row['healthy'], [True] * 19)
        self.assertEqual(r['availability'], 50.0)

