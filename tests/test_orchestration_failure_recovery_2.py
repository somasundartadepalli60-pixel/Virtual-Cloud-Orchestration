import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_2(self):
        r = simulate({'hosts': 2, 'slots': 4, 'replicas': 4, 'ticks': 6, 'demand': 20, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 2)
            else:
                self.assertEqual(row['running'], 4)
                self.assertEqual(row['served'], 20)
                self.assertEqual(row['healthy'], [True] * 2)
        self.assertEqual(r['availability'], 50.0)

