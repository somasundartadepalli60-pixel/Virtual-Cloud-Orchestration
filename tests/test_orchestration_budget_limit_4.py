import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_budget_limit_4(self):
        r = simulate({'hosts': 2, 'slots': 4, 'replicas': 4, 'ticks': 5, 'demand': 20, 'throughput': 10, 'failure': 0, 'workload': 'steady', 'autoscale': False, 'host_cost': 1, 'replica_cost': 0.5, 'budget': 4})
        self.assertEqual(r['cost'], 20.0)
        self.assertTrue(r['budget_exceeded'])
        self.assertIn('Estimated spending exceeds the configured budget.', r['recommendations'])

