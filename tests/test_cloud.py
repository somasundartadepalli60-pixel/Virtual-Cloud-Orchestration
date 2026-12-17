import unittest
from engine import simulate, compare, place, validate

class CloudTests(unittest.TestCase):
    def test_placement(self):
        self.assertEqual(place([True]*3, 5, 4, 'spread'), [2,2,1])
        self.assertEqual(place([True]*3, 5, 4, 'pack'), [4,1,0])
    def test_failed_host(self):
        self.assertEqual(place([False, True], 4, 2, 'pack'), [0,2])
    def test_outage(self):
        r=simulate({'failure':1,'recovery':0})
        self.assertEqual(r['served'],0)
    def test_no_demand(self):
        self.assertIsNone(simulate({'demand':0})['availability'])
    def test_validation(self):
        for data in ({'hosts':0},{'replicas':901},{'failure':float('nan')},{'autoscale':1},{'unknown':1}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                validate(data)
    def test_comparison(self):
        self.assertEqual(len(compare({})),4)
    def test_budget(self):
        self.assertTrue(simulate({'budget':0})['budget_exceeded'])
    def test_replay(self):
        self.assertEqual(simulate({}),simulate({}))
