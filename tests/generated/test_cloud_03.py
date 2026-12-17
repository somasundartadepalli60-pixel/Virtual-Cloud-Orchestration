"""Generated capacity and accounting benchmark cases."""
import unittest
from engine import simulate

class CloudBenchmarks(unittest.TestCase):
    def test_case_0600(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 1, 'demand': 135, 'throughput': 38, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 600, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0601(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 8, 'demand': 63, 'throughput': 34, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 601, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0602(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 2, 'demand': 75, 'throughput': 19, 'ticks': 2, 'failure': 0, 'recovery': 1, 'seed': 602, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0603(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 11, 'demand': 150, 'throughput': 3, 'ticks': 12, 'failure': 0.5, 'recovery': 0, 'seed': 603, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0604(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 6, 'demand': 44, 'throughput': 7, 'ticks': 5, 'failure': 0.1, 'recovery': 0, 'seed': 604, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0605(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 12, 'demand': 132, 'throughput': 29, 'ticks': 1, 'failure': 0.1, 'recovery': 0.3, 'seed': 605, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0606(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 9, 'demand': 46, 'throughput': 34, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 606, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0607(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 2, 'demand': 28, 'throughput': 1, 'ticks': 4, 'failure': 0.5, 'recovery': 0.3, 'seed': 607, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0608(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 3, 'demand': 104, 'throughput': 8, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 608, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0609(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 8, 'demand': 109, 'throughput': 23, 'ticks': 6, 'failure': 0, 'recovery': 0, 'seed': 609, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0610(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 21, 'throughput': 26, 'ticks': 5, 'failure': 0, 'recovery': 1, 'seed': 610, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0611(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 25, 'demand': 55, 'throughput': 2, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 611, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0612(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 8, 'demand': 15, 'throughput': 10, 'ticks': 7, 'failure': 0.5, 'recovery': 1, 'seed': 612, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0613(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 35, 'demand': 26, 'throughput': 6, 'ticks': 2, 'failure': 0.5, 'recovery': 1, 'seed': 613, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0614(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 129, 'throughput': 25, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 614, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0615(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 2, 'demand': 26, 'throughput': 1, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 615, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0616(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 7, 'demand': 54, 'throughput': 22, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 616, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0617(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 8, 'demand': 5, 'throughput': 11, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 617, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0618(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 26, 'demand': 44, 'throughput': 17, 'ticks': 5, 'failure': 0, 'recovery': 0, 'seed': 618, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0619(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 14, 'demand': 112, 'throughput': 2, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 619, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0620(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 5, 'demand': 98, 'throughput': 22, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 620, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0621(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 5, 'demand': 72, 'throughput': 4, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 621, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0622(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 7, 'demand': 65, 'throughput': 5, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 622, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0623(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 56, 'demand': 48, 'throughput': 5, 'ticks': 7, 'failure': 0.1, 'recovery': 1, 'seed': 623, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0624(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 1, 'demand': 10, 'throughput': 30, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 624, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0625(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 2, 'demand': 134, 'throughput': 6, 'ticks': 1, 'failure': 0.1, 'recovery': 0.3, 'seed': 625, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0626(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 1, 'demand': 76, 'throughput': 33, 'ticks': 1, 'failure': 0.1, 'recovery': 0, 'seed': 626, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0627(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 1, 'demand': 131, 'throughput': 15, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 627, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0628(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 6, 'demand': 48, 'throughput': 19, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 628, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0629(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 8, 'demand': 18, 'throughput': 12, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 629, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0630(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 10, 'demand': 90, 'throughput': 26, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 630, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0631(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 1, 'demand': 17, 'throughput': 6, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 631, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0632(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 6, 'demand': 136, 'throughput': 28, 'ticks': 6, 'failure': 0, 'recovery': 0.3, 'seed': 632, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0633(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 20, 'demand': 68, 'throughput': 25, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 633, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0634(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 3, 'demand': 108, 'throughput': 29, 'ticks': 12, 'failure': 0, 'recovery': 0, 'seed': 634, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0635(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 3, 'demand': 142, 'throughput': 16, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 635, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0636(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 3, 'demand': 63, 'throughput': 33, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 636, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0637(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 2, 'demand': 2, 'throughput': 3, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 637, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0638(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 4, 'demand': 88, 'throughput': 17, 'ticks': 11, 'failure': 1, 'recovery': 1, 'seed': 638, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0639(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 4, 'demand': 3, 'throughput': 11, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 639, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0640(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 5, 'demand': 140, 'throughput': 17, 'ticks': 3, 'failure': 0.5, 'recovery': 0.3, 'seed': 640, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0641(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 3, 'demand': 107, 'throughput': 8, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 641, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0642(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 17, 'demand': 67, 'throughput': 8, 'ticks': 10, 'failure': 1, 'recovery': 1, 'seed': 642, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0643(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 10, 'demand': 73, 'throughput': 28, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 643, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0644(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 1, 'demand': 63, 'throughput': 29, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 644, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0645(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 9, 'demand': 66, 'throughput': 19, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 645, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0646(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 39, 'throughput': 11, 'ticks': 11, 'failure': 0.5, 'recovery': 1, 'seed': 646, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0647(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 3, 'demand': 91, 'throughput': 6, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 647, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0648(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 9, 'demand': 24, 'throughput': 1, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 648, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0649(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 11, 'demand': 57, 'throughput': 18, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 649, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0650(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 3, 'demand': 73, 'throughput': 29, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 650, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0651(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 41, 'demand': 104, 'throughput': 23, 'ticks': 10, 'failure': 1, 'recovery': 0, 'seed': 651, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0652(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 6, 'demand': 51, 'throughput': 15, 'ticks': 11, 'failure': 0.5, 'recovery': 1, 'seed': 652, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0653(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 3, 'demand': 51, 'throughput': 39, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 653, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0654(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 1, 'demand': 8, 'throughput': 3, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 654, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0655(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 56, 'demand': 136, 'throughput': 26, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 655, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0656(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 4, 'demand': 47, 'throughput': 28, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 656, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0657(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 5, 'demand': 0, 'throughput': 22, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 657, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0658(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 29, 'demand': 104, 'throughput': 17, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 658, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0659(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 48, 'demand': 87, 'throughput': 38, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 659, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0660(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 8, 'demand': 77, 'throughput': 7, 'ticks': 10, 'failure': 0.1, 'recovery': 0, 'seed': 660, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0661(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 3, 'demand': 136, 'throughput': 12, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 661, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0662(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 6, 'demand': 80, 'throughput': 34, 'ticks': 2, 'failure': 1, 'recovery': 1, 'seed': 662, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0663(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 123, 'throughput': 17, 'ticks': 12, 'failure': 0.1, 'recovery': 0, 'seed': 663, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0664(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 14, 'demand': 108, 'throughput': 40, 'ticks': 5, 'failure': 0.1, 'recovery': 1, 'seed': 664, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0665(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 1, 'demand': 146, 'throughput': 2, 'ticks': 3, 'failure': 0.5, 'recovery': 1, 'seed': 665, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0666(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 21, 'demand': 51, 'throughput': 14, 'ticks': 9, 'failure': 0.1, 'recovery': 1, 'seed': 666, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0667(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 6, 'demand': 107, 'throughput': 20, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 667, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0668(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 6, 'demand': 13, 'throughput': 17, 'ticks': 9, 'failure': 0.1, 'recovery': 1, 'seed': 668, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0669(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 3, 'demand': 112, 'throughput': 21, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 669, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0670(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 1, 'demand': 138, 'throughput': 29, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 670, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0671(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 5, 'demand': 28, 'throughput': 1, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 671, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0672(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 4, 'demand': 31, 'throughput': 3, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 672, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0673(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 20, 'demand': 140, 'throughput': 31, 'ticks': 5, 'failure': 0, 'recovery': 0.3, 'seed': 673, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0674(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 4, 'demand': 9, 'throughput': 28, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 674, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0675(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 8, 'demand': 37, 'throughput': 32, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 675, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0676(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 4, 'demand': 27, 'throughput': 5, 'ticks': 8, 'failure': 0, 'recovery': 0.3, 'seed': 676, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0677(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 2, 'demand': 126, 'throughput': 16, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 677, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0678(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 16, 'demand': 48, 'throughput': 19, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 678, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0679(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 3, 'demand': 51, 'throughput': 30, 'ticks': 2, 'failure': 0.5, 'recovery': 0.3, 'seed': 679, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0680(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 4, 'demand': 38, 'throughput': 22, 'ticks': 11, 'failure': 0.5, 'recovery': 0.3, 'seed': 680, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0681(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 12, 'demand': 142, 'throughput': 17, 'ticks': 9, 'failure': 0.5, 'recovery': 1, 'seed': 681, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0682(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 12, 'demand': 141, 'throughput': 25, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 682, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0683(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 1, 'demand': 124, 'throughput': 26, 'ticks': 8, 'failure': 0, 'recovery': 0, 'seed': 683, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0684(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 19, 'demand': 109, 'throughput': 11, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 684, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0685(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 4, 'demand': 57, 'throughput': 40, 'ticks': 3, 'failure': 0.5, 'recovery': 1, 'seed': 685, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0686(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 4, 'demand': 109, 'throughput': 35, 'ticks': 5, 'failure': 1, 'recovery': 0, 'seed': 686, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0687(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 13, 'demand': 80, 'throughput': 1, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 687, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0688(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 6, 'demand': 111, 'throughput': 28, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 688, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0689(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 4, 'demand': 139, 'throughput': 1, 'ticks': 6, 'failure': 1, 'recovery': 1, 'seed': 689, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0690(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 2, 'demand': 115, 'throughput': 36, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 690, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0691(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 2, 'demand': 140, 'throughput': 17, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 691, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0692(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 31, 'demand': 60, 'throughput': 16, 'ticks': 6, 'failure': 0.1, 'recovery': 0.3, 'seed': 692, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0693(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 9, 'demand': 128, 'throughput': 35, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 693, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0694(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 19, 'demand': 119, 'throughput': 39, 'ticks': 4, 'failure': 0.1, 'recovery': 0.3, 'seed': 694, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0695(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 7, 'demand': 104, 'throughput': 32, 'ticks': 10, 'failure': 1, 'recovery': 1, 'seed': 695, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0696(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 4, 'demand': 84, 'throughput': 9, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 696, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0697(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 2, 'demand': 35, 'throughput': 4, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 697, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0698(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 7, 'demand': 110, 'throughput': 25, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 698, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0699(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 6, 'demand': 24, 'throughput': 5, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 699, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0700(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 4, 'demand': 147, 'throughput': 9, 'ticks': 8, 'failure': 1, 'recovery': 1, 'seed': 700, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0701(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 8, 'demand': 75, 'throughput': 12, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 701, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0702(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 5, 'demand': 136, 'throughput': 9, 'ticks': 5, 'failure': 1, 'recovery': 0, 'seed': 702, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0703(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 5, 'demand': 149, 'throughput': 10, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 703, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0704(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 2, 'demand': 95, 'throughput': 24, 'ticks': 7, 'failure': 0.5, 'recovery': 1, 'seed': 704, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0705(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 9, 'demand': 110, 'throughput': 36, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 705, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0706(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 2, 'demand': 84, 'throughput': 12, 'ticks': 8, 'failure': 0.1, 'recovery': 0, 'seed': 706, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0707(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 5, 'demand': 36, 'throughput': 21, 'ticks': 11, 'failure': 0.1, 'recovery': 0, 'seed': 707, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0708(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 6, 'demand': 36, 'throughput': 6, 'ticks': 4, 'failure': 0.5, 'recovery': 1, 'seed': 708, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0709(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 22, 'demand': 104, 'throughput': 22, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 709, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0710(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 8, 'demand': 74, 'throughput': 21, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 710, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0711(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 5, 'demand': 50, 'throughput': 14, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 711, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0712(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 7, 'demand': 49, 'throughput': 9, 'ticks': 3, 'failure': 0.5, 'recovery': 0, 'seed': 712, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0713(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 3, 'demand': 79, 'throughput': 22, 'ticks': 9, 'failure': 0.1, 'recovery': 0.3, 'seed': 713, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0714(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 8, 'demand': 79, 'throughput': 14, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 714, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0715(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 20, 'demand': 45, 'throughput': 7, 'ticks': 11, 'failure': 1, 'recovery': 0.3, 'seed': 715, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0716(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 19, 'demand': 63, 'throughput': 15, 'ticks': 8, 'failure': 0, 'recovery': 1, 'seed': 716, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0717(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 4, 'demand': 12, 'throughput': 20, 'ticks': 2, 'failure': 1, 'recovery': 1, 'seed': 717, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0718(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 7, 'demand': 113, 'throughput': 40, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 718, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0719(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 40, 'demand': 41, 'throughput': 19, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 719, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0720(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 2, 'demand': 139, 'throughput': 10, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 720, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0721(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 8, 'demand': 70, 'throughput': 4, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 721, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0722(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 5, 'demand': 103, 'throughput': 5, 'ticks': 11, 'failure': 0.5, 'recovery': 0, 'seed': 722, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0723(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 51, 'demand': 120, 'throughput': 40, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 723, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0724(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 33, 'demand': 23, 'throughput': 20, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 724, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0725(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 1, 'demand': 116, 'throughput': 27, 'ticks': 8, 'failure': 1, 'recovery': 0, 'seed': 725, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0726(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 26, 'demand': 44, 'throughput': 15, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 726, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0727(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 6, 'demand': 141, 'throughput': 9, 'ticks': 5, 'failure': 0.1, 'recovery': 1, 'seed': 727, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0728(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 28, 'demand': 114, 'throughput': 4, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 728, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0729(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 6, 'demand': 92, 'throughput': 24, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 729, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0730(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 1, 'demand': 33, 'throughput': 12, 'ticks': 3, 'failure': 0.5, 'recovery': 1, 'seed': 730, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0731(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 34, 'demand': 126, 'throughput': 7, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 731, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0732(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 6, 'demand': 119, 'throughput': 31, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 732, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0733(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 29, 'demand': 5, 'throughput': 25, 'ticks': 6, 'failure': 0, 'recovery': 0, 'seed': 733, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0734(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 20, 'demand': 119, 'throughput': 26, 'ticks': 7, 'failure': 0.1, 'recovery': 0, 'seed': 734, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0735(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 27, 'demand': 7, 'throughput': 22, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 735, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0736(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 3, 'demand': 25, 'throughput': 37, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 736, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0737(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 23, 'demand': 60, 'throughput': 11, 'ticks': 3, 'failure': 0.5, 'recovery': 1, 'seed': 737, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0738(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 8, 'demand': 49, 'throughput': 40, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 738, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0739(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 13, 'demand': 135, 'throughput': 34, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 739, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0740(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 4, 'demand': 7, 'throughput': 32, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 740, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0741(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 10, 'demand': 81, 'throughput': 16, 'ticks': 6, 'failure': 1, 'recovery': 1, 'seed': 741, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0742(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 12, 'demand': 88, 'throughput': 18, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 742, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0743(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 3, 'demand': 130, 'throughput': 6, 'ticks': 5, 'failure': 0, 'recovery': 0.3, 'seed': 743, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0744(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 4, 'demand': 136, 'throughput': 9, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 744, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0745(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 8, 'demand': 113, 'throughput': 31, 'ticks': 12, 'failure': 0.5, 'recovery': 0, 'seed': 745, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0746(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 17, 'demand': 35, 'throughput': 26, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 746, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0747(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 16, 'demand': 1, 'throughput': 22, 'ticks': 4, 'failure': 0.1, 'recovery': 0.3, 'seed': 747, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0748(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 2, 'demand': 149, 'throughput': 37, 'ticks': 6, 'failure': 0, 'recovery': 0, 'seed': 748, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0749(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 1, 'demand': 24, 'throughput': 38, 'ticks': 9, 'failure': 0.5, 'recovery': 1, 'seed': 749, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0750(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 5, 'demand': 142, 'throughput': 38, 'ticks': 8, 'failure': 0.5, 'recovery': 1, 'seed': 750, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0751(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 9, 'demand': 41, 'throughput': 5, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 751, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0752(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 6, 'demand': 7, 'throughput': 39, 'ticks': 12, 'failure': 0, 'recovery': 0.3, 'seed': 752, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0753(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 10, 'demand': 27, 'throughput': 7, 'ticks': 9, 'failure': 0, 'recovery': 1, 'seed': 753, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0754(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 5, 'demand': 18, 'throughput': 28, 'ticks': 10, 'failure': 0.5, 'recovery': 1, 'seed': 754, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0755(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 6, 'demand': 139, 'throughput': 12, 'ticks': 3, 'failure': 1, 'recovery': 0.3, 'seed': 755, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0756(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 3, 'demand': 75, 'throughput': 33, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 756, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0757(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 16, 'demand': 137, 'throughput': 8, 'ticks': 8, 'failure': 0.1, 'recovery': 0, 'seed': 757, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0758(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 19, 'demand': 112, 'throughput': 19, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 758, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0759(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 4, 'demand': 64, 'throughput': 34, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 759, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0760(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 1, 'demand': 85, 'throughput': 7, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 760, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0761(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 31, 'demand': 86, 'throughput': 16, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 761, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0762(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 13, 'demand': 125, 'throughput': 34, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 762, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0763(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 6, 'demand': 28, 'throughput': 37, 'ticks': 11, 'failure': 1, 'recovery': 0, 'seed': 763, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0764(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 3, 'demand': 138, 'throughput': 13, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 764, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0765(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 26, 'demand': 82, 'throughput': 13, 'ticks': 8, 'failure': 1, 'recovery': 0, 'seed': 765, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0766(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 6, 'demand': 64, 'throughput': 27, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 766, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0767(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 6, 'demand': 142, 'throughput': 11, 'ticks': 9, 'failure': 0.1, 'recovery': 0.3, 'seed': 767, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0768(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 3, 'demand': 67, 'throughput': 25, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 768, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0769(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 1, 'demand': 109, 'throughput': 30, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 769, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0770(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 1, 'demand': 21, 'throughput': 6, 'ticks': 1, 'failure': 1, 'recovery': 1, 'seed': 770, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0771(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 2, 'demand': 38, 'throughput': 4, 'ticks': 6, 'failure': 0.1, 'recovery': 1, 'seed': 771, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0772(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 3, 'demand': 136, 'throughput': 6, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 772, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0773(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 3, 'demand': 135, 'throughput': 31, 'ticks': 8, 'failure': 0, 'recovery': 0.3, 'seed': 773, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0774(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 11, 'demand': 56, 'throughput': 27, 'ticks': 3, 'failure': 0, 'recovery': 1, 'seed': 774, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0775(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 1, 'demand': 91, 'throughput': 18, 'ticks': 7, 'failure': 0.1, 'recovery': 1, 'seed': 775, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0776(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 3, 'demand': 28, 'throughput': 14, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 776, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0777(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 4, 'demand': 88, 'throughput': 12, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 777, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0778(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 1, 'demand': 88, 'throughput': 34, 'ticks': 5, 'failure': 0.1, 'recovery': 0, 'seed': 778, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0779(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 8, 'demand': 65, 'throughput': 31, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 779, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0780(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 18, 'demand': 72, 'throughput': 31, 'ticks': 6, 'failure': 0.5, 'recovery': 1, 'seed': 780, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0781(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 11, 'demand': 26, 'throughput': 35, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 781, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0782(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 4, 'demand': 16, 'throughput': 36, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 782, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0783(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 7, 'demand': 51, 'throughput': 31, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 783, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0784(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 3, 'demand': 73, 'throughput': 7, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 784, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0785(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 149, 'throughput': 25, 'ticks': 7, 'failure': 0.1, 'recovery': 1, 'seed': 785, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0786(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 2, 'demand': 134, 'throughput': 18, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 786, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0787(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 2, 'demand': 51, 'throughput': 20, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 787, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0788(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 13, 'demand': 115, 'throughput': 22, 'ticks': 3, 'failure': 1, 'recovery': 0.3, 'seed': 788, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0789(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 25, 'throughput': 10, 'ticks': 10, 'failure': 1, 'recovery': 0, 'seed': 789, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0790(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 81, 'throughput': 37, 'ticks': 9, 'failure': 1, 'recovery': 1, 'seed': 790, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0791(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 4, 'demand': 120, 'throughput': 37, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 791, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0792(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 12, 'demand': 30, 'throughput': 15, 'ticks': 1, 'failure': 0, 'recovery': 1, 'seed': 792, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0793(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 3, 'demand': 130, 'throughput': 31, 'ticks': 1, 'failure': 0, 'recovery': 0.3, 'seed': 793, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0794(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 5, 'demand': 93, 'throughput': 35, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 794, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0795(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 2, 'demand': 110, 'throughput': 26, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 795, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0796(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 5, 'demand': 88, 'throughput': 33, 'ticks': 5, 'failure': 1, 'recovery': 0, 'seed': 796, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0797(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 1, 'demand': 69, 'throughput': 15, 'ticks': 5, 'failure': 0, 'recovery': 0, 'seed': 797, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0798(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 19, 'demand': 49, 'throughput': 28, 'ticks': 7, 'failure': 0.5, 'recovery': 0, 'seed': 798, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_0799(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 13, 'demand': 80, 'throughput': 18, 'ticks': 9, 'failure': 0.1, 'recovery': 0, 'seed': 799, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

