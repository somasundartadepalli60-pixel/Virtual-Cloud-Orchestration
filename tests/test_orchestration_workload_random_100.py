import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_workload_random_100(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 8, 'ticks': 20, 'demand': 100, 'throughput': 100, 'failure': 0, 'recovery': 1, 'workload': 'random', 'autoscale': False, 'seed': 42}
        r = simulate(config)
        loads = [row['demand'] for row in r['timeline']]
        self.assertEqual(r['served'], r['demand'])
        self.assertEqual(r['dropped'], 0)
        self.assertTrue(all(0 <= x <= 200 for x in loads))
        self.assertEqual(r, simulate(config))

