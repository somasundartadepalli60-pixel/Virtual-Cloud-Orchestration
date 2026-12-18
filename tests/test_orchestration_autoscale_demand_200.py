import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_autoscale_demand_200(self):
        r = simulate({'hosts': 4, 'slots': 8, 'replicas': 1, 'ticks': 5, 'demand': 200, 'throughput': 10, 'failure': 0, 'recovery': 1, 'workload': 'steady', 'autoscale': True})
        for row in r['timeline']:
            self.assertEqual(row['desired'], 25)
            self.assertEqual(row['running'], 25)
            self.assertEqual(row['pending'], 0)
            self.assertEqual(row['served'], 200)
        self.assertEqual(r['availability'], 100.0)

