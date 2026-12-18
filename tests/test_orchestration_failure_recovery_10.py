import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_failure_recovery_10(self):
        r = simulate({'hosts': 10, 'slots': 4, 'replicas': 20, 'ticks': 6, 'demand': 100, 'throughput': 10, 'failure': 1, 'recovery': 1, 'workload': 'steady', 'autoscale': False})
        for row in r['timeline']:
            if row['tick'] % 2:
                self.assertEqual(row['running'], 0)
                self.assertEqual(row['served'], 0)
                self.assertEqual(row['healthy'], [False] * 10)
            else:
                self.assertEqual(row['running'], 20)
                self.assertEqual(row['served'], 100)
                self.assertEqual(row['healthy'], [True] * 10)
        self.assertEqual(r['availability'], 50.0)

