"""Generated capacity and accounting benchmark cases."""
import unittest
from engine import simulate

class CloudBenchmarks(unittest.TestCase):
    def test_case_1600(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 14, 'demand': 73, 'throughput': 9, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 1600, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1601(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 4, 'demand': 141, 'throughput': 9, 'ticks': 2, 'failure': 1, 'recovery': 1, 'seed': 1601, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1602(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 20, 'demand': 133, 'throughput': 22, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 1602, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1603(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 1, 'demand': 74, 'throughput': 17, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 1603, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1604(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 31, 'demand': 12, 'throughput': 27, 'ticks': 3, 'failure': 0, 'recovery': 1, 'seed': 1604, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1605(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 5, 'demand': 16, 'throughput': 36, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 1605, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1606(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 8, 'demand': 42, 'throughput': 15, 'ticks': 7, 'failure': 0.5, 'recovery': 1, 'seed': 1606, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1607(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 8, 'demand': 136, 'throughput': 35, 'ticks': 6, 'failure': 0, 'recovery': 0.3, 'seed': 1607, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1608(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 6, 'demand': 2, 'throughput': 35, 'ticks': 1, 'failure': 1, 'recovery': 0, 'seed': 1608, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1609(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 1, 'demand': 0, 'throughput': 9, 'ticks': 3, 'failure': 0, 'recovery': 1, 'seed': 1609, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1610(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 41, 'demand': 24, 'throughput': 20, 'ticks': 12, 'failure': 0, 'recovery': 0.3, 'seed': 1610, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1611(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 3, 'demand': 106, 'throughput': 20, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 1611, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1612(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 3, 'demand': 150, 'throughput': 14, 'ticks': 4, 'failure': 0.5, 'recovery': 1, 'seed': 1612, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1613(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 9, 'demand': 90, 'throughput': 28, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 1613, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1614(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 14, 'demand': 75, 'throughput': 1, 'ticks': 8, 'failure': 0, 'recovery': 0, 'seed': 1614, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1615(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 1, 'demand': 104, 'throughput': 40, 'ticks': 9, 'failure': 0.1, 'recovery': 0.3, 'seed': 1615, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1616(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 5, 'demand': 108, 'throughput': 14, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 1616, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1617(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 14, 'demand': 144, 'throughput': 30, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 1617, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1618(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 1, 'demand': 52, 'throughput': 39, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 1618, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1619(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 32, 'demand': 23, 'throughput': 2, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 1619, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1620(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 3, 'demand': 130, 'throughput': 9, 'ticks': 7, 'failure': 0, 'recovery': 0.3, 'seed': 1620, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1621(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 15, 'demand': 105, 'throughput': 33, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 1621, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1622(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 4, 'demand': 79, 'throughput': 27, 'ticks': 9, 'failure': 0.5, 'recovery': 1, 'seed': 1622, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1623(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 3, 'demand': 8, 'throughput': 1, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 1623, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1624(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 10, 'demand': 108, 'throughput': 31, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 1624, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1625(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 4, 'demand': 127, 'throughput': 2, 'ticks': 1, 'failure': 0, 'recovery': 0.3, 'seed': 1625, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1626(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 1, 'demand': 139, 'throughput': 34, 'ticks': 3, 'failure': 0.5, 'recovery': 0.3, 'seed': 1626, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1627(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 1, 'demand': 35, 'throughput': 7, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 1627, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1628(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 1, 'demand': 48, 'throughput': 23, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 1628, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1629(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 8, 'demand': 111, 'throughput': 27, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 1629, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1630(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 3, 'demand': 8, 'throughput': 25, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 1630, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1631(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 20, 'demand': 121, 'throughput': 8, 'ticks': 8, 'failure': 0, 'recovery': 0.3, 'seed': 1631, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1632(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 21, 'demand': 111, 'throughput': 31, 'ticks': 6, 'failure': 0.1, 'recovery': 0, 'seed': 1632, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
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

    def test_case_1633(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 4, 'demand': 64, 'throughput': 26, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 1633, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1634(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 6, 'demand': 46, 'throughput': 19, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 1634, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1635(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 1, 'demand': 70, 'throughput': 16, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 1635, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1636(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 2, 'demand': 62, 'throughput': 16, 'ticks': 12, 'failure': 0, 'recovery': 0, 'seed': 1636, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1637(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 12, 'demand': 80, 'throughput': 35, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 1637, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1638(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 17, 'demand': 87, 'throughput': 20, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 1638, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1639(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 2, 'demand': 130, 'throughput': 18, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 1639, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1640(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 1, 'demand': 32, 'throughput': 22, 'ticks': 6, 'failure': 0.1, 'recovery': 0.3, 'seed': 1640, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1641(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 2, 'demand': 53, 'throughput': 25, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 1641, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1642(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 29, 'demand': 37, 'throughput': 10, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 1642, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1643(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 4, 'demand': 126, 'throughput': 30, 'ticks': 4, 'failure': 0.1, 'recovery': 0.3, 'seed': 1643, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1644(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 14, 'demand': 73, 'throughput': 7, 'ticks': 1, 'failure': 0, 'recovery': 0, 'seed': 1644, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1645(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 11, 'demand': 82, 'throughput': 13, 'ticks': 11, 'failure': 0, 'recovery': 1, 'seed': 1645, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1646(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 1, 'demand': 129, 'throughput': 22, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 1646, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1647(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 1, 'demand': 39, 'throughput': 1, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 1647, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1648(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 13, 'demand': 55, 'throughput': 40, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 1648, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1649(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 3, 'demand': 72, 'throughput': 3, 'ticks': 3, 'failure': 0.5, 'recovery': 0.3, 'seed': 1649, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1650(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 6, 'demand': 144, 'throughput': 14, 'ticks': 7, 'failure': 0.1, 'recovery': 1, 'seed': 1650, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1651(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 28, 'demand': 30, 'throughput': 3, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 1651, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1652(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 17, 'demand': 127, 'throughput': 25, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 1652, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1653(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 16, 'demand': 27, 'throughput': 16, 'ticks': 1, 'failure': 0.5, 'recovery': 1, 'seed': 1653, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1654(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 12, 'demand': 15, 'throughput': 23, 'ticks': 5, 'failure': 0, 'recovery': 1, 'seed': 1654, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1655(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 5, 'demand': 138, 'throughput': 34, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 1655, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1656(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 2, 'demand': 13, 'throughput': 15, 'ticks': 11, 'failure': 1, 'recovery': 0, 'seed': 1656, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1657(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 14, 'demand': 17, 'throughput': 5, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 1657, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1658(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 14, 'demand': 123, 'throughput': 9, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 1658, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1659(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 17, 'demand': 96, 'throughput': 37, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 1659, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1660(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 40, 'demand': 92, 'throughput': 28, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 1660, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1661(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 14, 'demand': 66, 'throughput': 1, 'ticks': 11, 'failure': 0, 'recovery': 1, 'seed': 1661, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1662(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 53, 'demand': 106, 'throughput': 14, 'ticks': 11, 'failure': 0.5, 'recovery': 0.3, 'seed': 1662, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1663(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 16, 'demand': 63, 'throughput': 15, 'ticks': 8, 'failure': 0, 'recovery': 0.3, 'seed': 1663, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1664(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 36, 'demand': 69, 'throughput': 39, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 1664, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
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

    def test_case_1665(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 15, 'demand': 16, 'throughput': 1, 'ticks': 9, 'failure': 0, 'recovery': 1, 'seed': 1665, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1666(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 4, 'demand': 130, 'throughput': 31, 'ticks': 12, 'failure': 0.1, 'recovery': 0, 'seed': 1666, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1667(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 2, 'demand': 73, 'throughput': 1, 'ticks': 8, 'failure': 0.1, 'recovery': 0, 'seed': 1667, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1668(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 13, 'demand': 89, 'throughput': 13, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 1668, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1669(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 133, 'throughput': 16, 'ticks': 6, 'failure': 1, 'recovery': 1, 'seed': 1669, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1670(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 3, 'demand': 30, 'throughput': 15, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 1670, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1671(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 7, 'demand': 136, 'throughput': 25, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 1671, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1672(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 36, 'demand': 20, 'throughput': 2, 'ticks': 7, 'failure': 0.1, 'recovery': 0, 'seed': 1672, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1673(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 3, 'demand': 95, 'throughput': 29, 'ticks': 3, 'failure': 0.1, 'recovery': 0.3, 'seed': 1673, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1674(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 19, 'demand': 107, 'throughput': 1, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 1674, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1675(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 2, 'demand': 84, 'throughput': 7, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 1675, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1676(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 17, 'demand': 4, 'throughput': 13, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 1676, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1677(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 7, 'demand': 130, 'throughput': 27, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 1677, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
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

    def test_case_1678(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 2, 'demand': 113, 'throughput': 16, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 1678, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1679(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 4, 'demand': 142, 'throughput': 30, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 1679, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1680(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 18, 'demand': 123, 'throughput': 40, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 1680, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1681(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 32, 'demand': 83, 'throughput': 32, 'ticks': 12, 'failure': 0.5, 'recovery': 0.3, 'seed': 1681, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1682(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 8, 'demand': 141, 'throughput': 14, 'ticks': 6, 'failure': 0, 'recovery': 0.3, 'seed': 1682, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1683(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 1, 'demand': 126, 'throughput': 18, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 1683, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1684(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 8, 'demand': 48, 'throughput': 10, 'ticks': 6, 'failure': 0.5, 'recovery': 1, 'seed': 1684, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1685(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 67, 'throughput': 29, 'ticks': 11, 'failure': 0, 'recovery': 1, 'seed': 1685, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1686(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 4, 'demand': 15, 'throughput': 38, 'ticks': 10, 'failure': 0.1, 'recovery': 0, 'seed': 1686, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1687(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 4, 'demand': 148, 'throughput': 32, 'ticks': 5, 'failure': 0.1, 'recovery': 0.3, 'seed': 1687, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1688(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 46, 'demand': 27, 'throughput': 29, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 1688, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1689(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 21, 'demand': 115, 'throughput': 21, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 1689, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1690(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 4, 'demand': 14, 'throughput': 16, 'ticks': 11, 'failure': 1, 'recovery': 0, 'seed': 1690, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1691(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 129, 'throughput': 3, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 1691, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1692(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 17, 'demand': 105, 'throughput': 1, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 1692, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1693(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 115, 'throughput': 14, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 1693, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1694(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 17, 'demand': 130, 'throughput': 33, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 1694, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1695(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 21, 'demand': 149, 'throughput': 29, 'ticks': 2, 'failure': 0, 'recovery': 1, 'seed': 1695, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1696(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 14, 'demand': 96, 'throughput': 25, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 1696, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1697(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 7, 'demand': 128, 'throughput': 32, 'ticks': 11, 'failure': 0, 'recovery': 0.3, 'seed': 1697, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1698(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 13, 'demand': 119, 'throughput': 6, 'ticks': 10, 'failure': 1, 'recovery': 0, 'seed': 1698, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1699(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 6, 'demand': 19, 'throughput': 40, 'ticks': 10, 'failure': 1, 'recovery': 0, 'seed': 1699, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1700(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 4, 'demand': 120, 'throughput': 37, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 1700, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1701(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 6, 'demand': 111, 'throughput': 4, 'ticks': 1, 'failure': 0.5, 'recovery': 1, 'seed': 1701, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1702(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 19, 'demand': 58, 'throughput': 30, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 1702, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1703(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 4, 'demand': 95, 'throughput': 28, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 1703, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1704(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 23, 'demand': 37, 'throughput': 18, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 1704, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1705(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 2, 'demand': 101, 'throughput': 32, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 1705, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1706(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 20, 'demand': 110, 'throughput': 31, 'ticks': 6, 'failure': 0.5, 'recovery': 1, 'seed': 1706, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1707(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 43, 'demand': 61, 'throughput': 37, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 1707, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1708(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 47, 'throughput': 6, 'ticks': 8, 'failure': 0, 'recovery': 1, 'seed': 1708, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1709(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 7, 'demand': 94, 'throughput': 35, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 1709, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1710(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 8, 'demand': 1, 'throughput': 9, 'ticks': 7, 'failure': 0.5, 'recovery': 0, 'seed': 1710, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1711(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 9, 'demand': 122, 'throughput': 37, 'ticks': 1, 'failure': 0.1, 'recovery': 0, 'seed': 1711, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1712(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 20, 'demand': 67, 'throughput': 14, 'ticks': 2, 'failure': 0, 'recovery': 1, 'seed': 1712, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1713(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 9, 'demand': 141, 'throughput': 1, 'ticks': 6, 'failure': 0, 'recovery': 0.3, 'seed': 1713, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1714(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 3, 'demand': 58, 'throughput': 20, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 1714, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1715(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 3, 'demand': 110, 'throughput': 25, 'ticks': 7, 'failure': 1, 'recovery': 0.3, 'seed': 1715, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1716(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 1, 'demand': 79, 'throughput': 32, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 1716, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1717(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 16, 'demand': 9, 'throughput': 39, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 1717, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1718(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 3, 'demand': 115, 'throughput': 13, 'ticks': 4, 'failure': 0.5, 'recovery': 0.3, 'seed': 1718, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1719(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 10, 'demand': 123, 'throughput': 20, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 1719, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1720(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 19, 'demand': 112, 'throughput': 30, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 1720, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1721(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 1, 'demand': 98, 'throughput': 38, 'ticks': 12, 'failure': 0.1, 'recovery': 0, 'seed': 1721, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1722(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 6, 'demand': 15, 'throughput': 37, 'ticks': 4, 'failure': 1, 'recovery': 1, 'seed': 1722, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1723(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 18, 'demand': 87, 'throughput': 40, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 1723, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1724(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 7, 'demand': 77, 'throughput': 8, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 1724, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1725(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 10, 'demand': 87, 'throughput': 29, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 1725, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1726(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 4, 'demand': 51, 'throughput': 3, 'ticks': 8, 'failure': 1, 'recovery': 0, 'seed': 1726, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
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

    def test_case_1727(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 9, 'demand': 5, 'throughput': 13, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 1727, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1728(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 13, 'demand': 34, 'throughput': 29, 'ticks': 12, 'failure': 0.1, 'recovery': 0, 'seed': 1728, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1729(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 2, 'demand': 100, 'throughput': 18, 'ticks': 3, 'failure': 0.1, 'recovery': 0.3, 'seed': 1729, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1730(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 17, 'demand': 3, 'throughput': 40, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 1730, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1731(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 20, 'demand': 60, 'throughput': 16, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 1731, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1732(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 30, 'demand': 10, 'throughput': 32, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 1732, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1733(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 3, 'demand': 128, 'throughput': 20, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 1733, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1734(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 5, 'demand': 139, 'throughput': 26, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 1734, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1735(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 5, 'demand': 54, 'throughput': 18, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 1735, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1736(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 17, 'demand': 140, 'throughput': 15, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 1736, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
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

    def test_case_1737(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 4, 'demand': 135, 'throughput': 2, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 1737, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1738(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 28, 'demand': 18, 'throughput': 16, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 1738, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1739(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 4, 'demand': 140, 'throughput': 12, 'ticks': 1, 'failure': 0, 'recovery': 1, 'seed': 1739, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1740(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 6, 'demand': 14, 'throughput': 4, 'ticks': 1, 'failure': 0, 'recovery': 1, 'seed': 1740, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1741(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 10, 'demand': 7, 'throughput': 9, 'ticks': 8, 'failure': 0.5, 'recovery': 1, 'seed': 1741, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1742(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 1, 'demand': 121, 'throughput': 40, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 1742, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1743(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 3, 'demand': 137, 'throughput': 3, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 1743, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1744(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 5, 'demand': 139, 'throughput': 34, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 1744, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1745(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 1, 'demand': 146, 'throughput': 1, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 1745, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1746(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 16, 'demand': 119, 'throughput': 20, 'ticks': 9, 'failure': 0.5, 'recovery': 1, 'seed': 1746, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1747(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 14, 'demand': 24, 'throughput': 27, 'ticks': 1, 'failure': 0, 'recovery': 0.3, 'seed': 1747, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1748(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 8, 'demand': 49, 'throughput': 28, 'ticks': 4, 'failure': 1, 'recovery': 1, 'seed': 1748, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1749(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 12, 'demand': 73, 'throughput': 20, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 1749, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1750(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 11, 'demand': 119, 'throughput': 1, 'ticks': 6, 'failure': 0.1, 'recovery': 0, 'seed': 1750, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1751(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 29, 'demand': 50, 'throughput': 26, 'ticks': 3, 'failure': 0.1, 'recovery': 0.3, 'seed': 1751, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1752(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 75, 'throughput': 7, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 1752, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1753(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 5, 'demand': 62, 'throughput': 19, 'ticks': 8, 'failure': 1, 'recovery': 1, 'seed': 1753, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1754(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 11, 'demand': 144, 'throughput': 34, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 1754, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1755(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 5, 'demand': 106, 'throughput': 19, 'ticks': 4, 'failure': 0.5, 'recovery': 0.3, 'seed': 1755, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1756(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 16, 'demand': 106, 'throughput': 35, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 1756, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1757(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 9, 'demand': 97, 'throughput': 34, 'ticks': 11, 'failure': 1, 'recovery': 1, 'seed': 1757, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1758(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 38, 'demand': 71, 'throughput': 36, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 1758, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1759(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 2, 'demand': 64, 'throughput': 17, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 1759, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1760(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 19, 'demand': 111, 'throughput': 34, 'ticks': 4, 'failure': 0, 'recovery': 0.3, 'seed': 1760, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1761(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 4, 'demand': 27, 'throughput': 38, 'ticks': 6, 'failure': 0.1, 'recovery': 0, 'seed': 1761, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1762(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 4, 'demand': 148, 'throughput': 12, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 1762, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1763(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 8, 'demand': 93, 'throughput': 37, 'ticks': 7, 'failure': 0.5, 'recovery': 0.3, 'seed': 1763, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1764(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 32, 'demand': 8, 'throughput': 2, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 1764, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1765(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 3, 'demand': 4, 'throughput': 11, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 1765, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1766(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 2, 'demand': 102, 'throughput': 13, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 1766, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1767(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 7, 'demand': 83, 'throughput': 37, 'ticks': 1, 'failure': 0, 'recovery': 0, 'seed': 1767, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1768(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 3, 'demand': 25, 'throughput': 10, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 1768, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1769(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 25, 'demand': 77, 'throughput': 25, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 1769, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1770(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 8, 'demand': 50, 'throughput': 11, 'ticks': 11, 'failure': 1, 'recovery': 0, 'seed': 1770, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1771(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 3, 'demand': 79, 'throughput': 38, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 1771, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1772(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 7, 'demand': 59, 'throughput': 5, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 1772, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1773(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 21, 'demand': 67, 'throughput': 18, 'ticks': 9, 'failure': 0.1, 'recovery': 0.3, 'seed': 1773, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1774(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 2, 'demand': 14, 'throughput': 21, 'ticks': 7, 'failure': 1, 'recovery': 0.3, 'seed': 1774, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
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

    def test_case_1775(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 1, 'demand': 53, 'throughput': 4, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 1775, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1776(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 3, 'demand': 93, 'throughput': 30, 'ticks': 10, 'failure': 1, 'recovery': 1, 'seed': 1776, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1777(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 27, 'demand': 107, 'throughput': 4, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 1777, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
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

    def test_case_1778(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 69, 'throughput': 19, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 1778, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1779(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 1, 'demand': 139, 'throughput': 29, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 1779, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1780(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 2, 'demand': 121, 'throughput': 31, 'ticks': 1, 'failure': 0.5, 'recovery': 1, 'seed': 1780, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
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

    def test_case_1781(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 4, 'demand': 84, 'throughput': 40, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 1781, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1782(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 9, 'demand': 68, 'throughput': 20, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 1782, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1783(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 8, 'demand': 79, 'throughput': 11, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 1783, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1784(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 4, 'demand': 57, 'throughput': 33, 'ticks': 11, 'failure': 1, 'recovery': 0.3, 'seed': 1784, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1785(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 7, 'demand': 52, 'throughput': 10, 'ticks': 8, 'failure': 1, 'recovery': 1, 'seed': 1785, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1786(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 3, 'demand': 109, 'throughput': 19, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 1786, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1787(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 10, 'demand': 24, 'throughput': 5, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 1787, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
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

    def test_case_1788(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 1, 'demand': 66, 'throughput': 17, 'ticks': 7, 'failure': 0.5, 'recovery': 0.3, 'seed': 1788, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

    def test_case_1789(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 8, 'demand': 42, 'throughput': 37, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 1789, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1790(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 1, 'demand': 69, 'throughput': 19, 'ticks': 1, 'failure': 0.1, 'recovery': 0, 'seed': 1790, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1791(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 24, 'demand': 132, 'throughput': 2, 'ticks': 7, 'failure': 0.5, 'recovery': 0.3, 'seed': 1791, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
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

    def test_case_1792(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 15, 'demand': 20, 'throughput': 36, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 1792, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1793(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 1, 'demand': 9, 'throughput': 19, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 1793, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1794(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 2, 'demand': 122, 'throughput': 26, 'ticks': 11, 'failure': 0, 'recovery': 0, 'seed': 1794, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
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

    def test_case_1795(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 8, 'demand': 58, 'throughput': 14, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 1795, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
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

    def test_case_1796(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 13, 'demand': 127, 'throughput': 40, 'ticks': 9, 'failure': 0.1, 'recovery': 0.3, 'seed': 1796, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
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

    def test_case_1797(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 4, 'demand': 47, 'throughput': 38, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 1797, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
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

    def test_case_1798(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 20, 'demand': 126, 'throughput': 19, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 1798, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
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

    def test_case_1799(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 9, 'demand': 55, 'throughput': 2, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 1799, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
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

