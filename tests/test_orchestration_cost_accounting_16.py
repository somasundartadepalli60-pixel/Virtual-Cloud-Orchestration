import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_cost_accounting_16(self):
        r = simulate({'hosts': 16, 'slots': 4, 'replicas': 32, 'ticks': 8, 'demand': 10, 'throughput': 10, 'failure': 0, 'recovery': 1, 'workload': 'steady', 'autoscale': False, 'host_cost': 0.5, 'replica_cost': 0.25, 'budget': 100000})
        self.assertAlmostEqual(r['cost'], 128, places=6)
        self.assertFalse(r['budget_exceeded'])
        for row in r['timeline']:
            self.assertAlmostEqual(row['cost'], row['tick'] * 16, places=6)

