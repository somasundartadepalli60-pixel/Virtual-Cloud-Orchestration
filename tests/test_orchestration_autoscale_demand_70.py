import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_autoscale_demand_70(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 1, 'ticks': 5, 'demand': 70, 'throughput': 10, 'failure': 0, 'recovery': 1, 'workload': 'steady', 'autoscale': True})
        for row in r['timeline']:
            self.assertEqual(row['desired'], 9)
            self.assertEqual(row['running'], 9)
            self.assertEqual(row['pending'], 0)
            self.assertEqual(row['served'], 70)
        self.assertEqual(r['availability'], 100.0)

