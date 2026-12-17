"""Generate explicit reproducible benchmark cases; these are generated test LOC."""
from pathlib import Path
import random
ROOT=Path(__file__).resolve().parents[1]/'tests'/'generated'
ROOT.mkdir(parents=True,exist_ok=True)
(ROOT/'__init__.py').touch()
rng=random.Random(6001)
for group in range(20):
    lines=['"""Generated capacity and accounting benchmark cases."""','import unittest','from engine import simulate','','class CloudBenchmarks(unittest.TestCase):']
    for i in range(200):
        hosts=rng.randint(1,8); slots=rng.randint(1,8)
        c=dict(hosts=hosts,slots=slots,replicas=rng.randint(1,hosts*slots),demand=rng.randint(0,150),throughput=rng.randint(1,40),ticks=rng.randint(1,12),failure=rng.choice([0,.1,.5,1]),recovery=rng.choice([0,.3,1]),seed=group*200+i,policy=rng.choice(['spread','pack']),workload=rng.choice(['steady','burst','ramp','random']),autoscale=rng.choice([True,False]))
        lines.extend([f'    def test_case_{group*200+i:04d}(self):',f'        config = {c!r}','        result = simulate(config)','        self.assertEqual(len(result["timeline"]), config["ticks"])','        self.assertEqual(result["served"] + result["dropped"], result["demand"])','        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))','        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))','        for row in result["timeline"]:','            self.assertEqual(row["running"], sum(row["allocation"]))','            self.assertEqual(row["running"] + row["pending"], row["desired"])','            self.assertLessEqual(row["served"], row["running"] * config["throughput"])','            self.assertEqual(row["served"] + row["dropped"], row["demand"])','            for up, count in zip(row["healthy"], row["allocation"]):','                self.assertTrue(0 <= count <= (config["slots"] if up else 0))',''])
    (ROOT/f'test_cloud_{group:02d}.py').write_text('\n'.join(lines)+'\n',encoding='utf-8')
