import unittest
from engine import simulate, validate, place, compare


class CloudRegression(unittest.TestCase):
    def test_policy_comparison_10(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 2, 'ticks': 10, 'demand': 10, 'throughput': 10, 'failure': 0, 'workload': 'steady', 'autoscale': False}
        r = {item['name']: item['result'] for item in compare(config)}
        self.assertEqual(set(r), {'Configured', 'Fixed spread', 'Elastic spread', 'Elastic pack'})
        self.assertEqual(r['Configured'], simulate(config))
        self.assertFalse(r['Fixed spread']['config']['autoscale'])
        self.assertTrue(r['Elastic spread']['config']['autoscale'])
        self.assertEqual(r['Elastic pack']['config']['policy'], 'pack')
        self.assertGreaterEqual(r['Elastic spread']['served'], r['Fixed spread']['served'])
        self.assertEqual(r['Elastic spread']['served'], r['Elastic pack']['served'])

