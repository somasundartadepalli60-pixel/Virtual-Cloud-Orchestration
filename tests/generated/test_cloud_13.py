"""Generated capacity and accounting benchmark cases."""
import unittest
from engine import simulate

class CloudBenchmarks(unittest.TestCase):
    def test_case_2600(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 2, 'demand': 22, 'throughput': 28, 'ticks': 1, 'failure': 0.1, 'recovery': 0, 'seed': 2600, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2601(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 17, 'demand': 14, 'throughput': 27, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 2601, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2602(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 8, 'demand': 94, 'throughput': 29, 'ticks': 1, 'failure': 0.1, 'recovery': 0, 'seed': 2602, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2603(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 4, 'demand': 110, 'throughput': 21, 'ticks': 7, 'failure': 0.5, 'recovery': 0, 'seed': 2603, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2604(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 4, 'demand': 81, 'throughput': 3, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 2604, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2605(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 3, 'demand': 40, 'throughput': 7, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 2605, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2606(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 85, 'throughput': 32, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 2606, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2607(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 1, 'demand': 74, 'throughput': 7, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 2607, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2608(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 4, 'demand': 58, 'throughput': 25, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 2608, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2609(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 23, 'demand': 64, 'throughput': 12, 'ticks': 1, 'failure': 0.1, 'recovery': 0.3, 'seed': 2609, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2610(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 5, 'demand': 66, 'throughput': 13, 'ticks': 2, 'failure': 0, 'recovery': 1, 'seed': 2610, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2611(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 4, 'demand': 40, 'throughput': 30, 'ticks': 5, 'failure': 0, 'recovery': 1, 'seed': 2611, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2612(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 4, 'demand': 105, 'throughput': 36, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 2612, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2613(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 31, 'demand': 136, 'throughput': 11, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 2613, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2614(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 2, 'demand': 73, 'throughput': 22, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 2614, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2615(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 2, 'demand': 27, 'throughput': 35, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 2615, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2616(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 3, 'demand': 137, 'throughput': 37, 'ticks': 3, 'failure': 1, 'recovery': 0.3, 'seed': 2616, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2617(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 1, 'demand': 14, 'throughput': 15, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 2617, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2618(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 2, 'demand': 129, 'throughput': 39, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 2618, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2619(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 11, 'demand': 98, 'throughput': 31, 'ticks': 7, 'failure': 0, 'recovery': 0.3, 'seed': 2619, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2620(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 11, 'demand': 107, 'throughput': 5, 'ticks': 5, 'failure': 0, 'recovery': 0.3, 'seed': 2620, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2621(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 1, 'demand': 28, 'throughput': 13, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 2621, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2622(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 4, 'demand': 114, 'throughput': 28, 'ticks': 7, 'failure': 0, 'recovery': 0.3, 'seed': 2622, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2623(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 7, 'demand': 131, 'throughput': 12, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 2623, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2624(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 7, 'demand': 65, 'throughput': 4, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 2624, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2625(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 10, 'demand': 112, 'throughput': 24, 'ticks': 11, 'failure': 0.5, 'recovery': 0, 'seed': 2625, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2626(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 17, 'demand': 53, 'throughput': 24, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 2626, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2627(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 8, 'demand': 141, 'throughput': 32, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 2627, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2628(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 25, 'demand': 82, 'throughput': 10, 'ticks': 11, 'failure': 0, 'recovery': 0.3, 'seed': 2628, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2629(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 15, 'demand': 75, 'throughput': 21, 'ticks': 8, 'failure': 0.5, 'recovery': 1, 'seed': 2629, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2630(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 15, 'demand': 137, 'throughput': 12, 'ticks': 10, 'failure': 0.5, 'recovery': 1, 'seed': 2630, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2631(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 15, 'demand': 83, 'throughput': 24, 'ticks': 3, 'failure': 1, 'recovery': 0.3, 'seed': 2631, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2632(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 6, 'demand': 1, 'throughput': 1, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 2632, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2633(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 17, 'demand': 37, 'throughput': 39, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 2633, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2634(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 34, 'demand': 52, 'throughput': 30, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 2634, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2635(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 7, 'demand': 40, 'throughput': 11, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 2635, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2636(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 15, 'demand': 150, 'throughput': 34, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 2636, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2637(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 2, 'demand': 46, 'throughput': 40, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 2637, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2638(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 1, 'demand': 83, 'throughput': 3, 'ticks': 11, 'failure': 0.5, 'recovery': 1, 'seed': 2638, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2639(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 13, 'demand': 92, 'throughput': 27, 'ticks': 5, 'failure': 1, 'recovery': 0.3, 'seed': 2639, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2640(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 1, 'demand': 141, 'throughput': 15, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 2640, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2641(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 2, 'demand': 22, 'throughput': 21, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 2641, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2642(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 48, 'demand': 22, 'throughput': 24, 'ticks': 9, 'failure': 1, 'recovery': 1, 'seed': 2642, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2643(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 26, 'demand': 56, 'throughput': 6, 'ticks': 5, 'failure': 0, 'recovery': 1, 'seed': 2643, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2644(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 3, 'demand': 147, 'throughput': 26, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 2644, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2645(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 16, 'demand': 149, 'throughput': 36, 'ticks': 8, 'failure': 0, 'recovery': 1, 'seed': 2645, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2646(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 7, 'demand': 87, 'throughput': 12, 'ticks': 10, 'failure': 1, 'recovery': 0, 'seed': 2646, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2647(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 6, 'demand': 113, 'throughput': 15, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 2647, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2648(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 11, 'demand': 123, 'throughput': 37, 'ticks': 7, 'failure': 0.1, 'recovery': 1, 'seed': 2648, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2649(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 4, 'demand': 3, 'throughput': 3, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 2649, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2650(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 60, 'demand': 85, 'throughput': 26, 'ticks': 3, 'failure': 1, 'recovery': 0.3, 'seed': 2650, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2651(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 27, 'demand': 18, 'throughput': 35, 'ticks': 9, 'failure': 0.1, 'recovery': 1, 'seed': 2651, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2652(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 2, 'demand': 79, 'throughput': 37, 'ticks': 12, 'failure': 0, 'recovery': 0, 'seed': 2652, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2653(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 10, 'demand': 10, 'throughput': 39, 'ticks': 1, 'failure': 0.1, 'recovery': 0.3, 'seed': 2653, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2654(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 15, 'demand': 141, 'throughput': 3, 'ticks': 5, 'failure': 0.1, 'recovery': 0, 'seed': 2654, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2655(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 3, 'demand': 119, 'throughput': 28, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 2655, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2656(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 24, 'demand': 73, 'throughput': 17, 'ticks': 1, 'failure': 1, 'recovery': 0, 'seed': 2656, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2657(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 7, 'demand': 17, 'throughput': 25, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 2657, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2658(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 5, 'demand': 100, 'throughput': 14, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 2658, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2659(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 10, 'demand': 19, 'throughput': 21, 'ticks': 5, 'failure': 0, 'recovery': 0.3, 'seed': 2659, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2660(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 48, 'demand': 115, 'throughput': 18, 'ticks': 1, 'failure': 0, 'recovery': 0, 'seed': 2660, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2661(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 3, 'demand': 83, 'throughput': 8, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 2661, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2662(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 1, 'demand': 120, 'throughput': 13, 'ticks': 1, 'failure': 1, 'recovery': 0, 'seed': 2662, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2663(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 6, 'demand': 46, 'throughput': 3, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 2663, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2664(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 22, 'demand': 3, 'throughput': 9, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 2664, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2665(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 128, 'throughput': 26, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 2665, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2666(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 27, 'demand': 7, 'throughput': 16, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 2666, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2667(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 28, 'demand': 100, 'throughput': 8, 'ticks': 11, 'failure': 0.5, 'recovery': 1, 'seed': 2667, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2668(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 16, 'demand': 48, 'throughput': 24, 'ticks': 8, 'failure': 1, 'recovery': 0, 'seed': 2668, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2669(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 7, 'demand': 123, 'throughput': 4, 'ticks': 5, 'failure': 1, 'recovery': 1, 'seed': 2669, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2670(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 10, 'demand': 138, 'throughput': 3, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 2670, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2671(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 2, 'demand': 108, 'throughput': 13, 'ticks': 8, 'failure': 0.5, 'recovery': 1, 'seed': 2671, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2672(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 6, 'demand': 132, 'throughput': 10, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 2672, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2673(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 3, 'demand': 66, 'throughput': 11, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 2673, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2674(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 14, 'demand': 84, 'throughput': 9, 'ticks': 11, 'failure': 1, 'recovery': 1, 'seed': 2674, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2675(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 11, 'demand': 145, 'throughput': 16, 'ticks': 7, 'failure': 0, 'recovery': 0, 'seed': 2675, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2676(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 15, 'demand': 81, 'throughput': 25, 'ticks': 12, 'failure': 0.1, 'recovery': 0, 'seed': 2676, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2677(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 16, 'demand': 26, 'throughput': 28, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 2677, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2678(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 18, 'demand': 35, 'throughput': 31, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 2678, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2679(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 3, 'demand': 137, 'throughput': 7, 'ticks': 4, 'failure': 0, 'recovery': 0.3, 'seed': 2679, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2680(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 33, 'demand': 65, 'throughput': 38, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 2680, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2681(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 2, 'demand': 26, 'throughput': 32, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 2681, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2682(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 3, 'demand': 39, 'throughput': 15, 'ticks': 5, 'failure': 0.1, 'recovery': 0.3, 'seed': 2682, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2683(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 7, 'demand': 125, 'throughput': 21, 'ticks': 7, 'failure': 0, 'recovery': 0.3, 'seed': 2683, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2684(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 19, 'demand': 145, 'throughput': 37, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 2684, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2685(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 1, 'demand': 119, 'throughput': 29, 'ticks': 9, 'failure': 0.1, 'recovery': 0, 'seed': 2685, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2686(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 18, 'demand': 31, 'throughput': 11, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 2686, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2687(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 2, 'demand': 140, 'throughput': 39, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 2687, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2688(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 2, 'demand': 71, 'throughput': 1, 'ticks': 11, 'failure': 0, 'recovery': 0, 'seed': 2688, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2689(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 1, 'demand': 132, 'throughput': 30, 'ticks': 7, 'failure': 0.1, 'recovery': 0.3, 'seed': 2689, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2690(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 1, 'demand': 59, 'throughput': 31, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 2690, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2691(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 5, 'demand': 139, 'throughput': 29, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 2691, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2692(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 7, 'demand': 24, 'throughput': 28, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 2692, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2693(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 1, 'demand': 137, 'throughput': 19, 'ticks': 1, 'failure': 0.5, 'recovery': 0, 'seed': 2693, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2694(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 4, 'demand': 63, 'throughput': 18, 'ticks': 8, 'failure': 0.1, 'recovery': 1, 'seed': 2694, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2695(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 7, 'demand': 96, 'throughput': 2, 'ticks': 4, 'failure': 0.5, 'recovery': 0.3, 'seed': 2695, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2696(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 31, 'demand': 35, 'throughput': 10, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 2696, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2697(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 6, 'demand': 127, 'throughput': 36, 'ticks': 8, 'failure': 0.1, 'recovery': 0.3, 'seed': 2697, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2698(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 1, 'demand': 13, 'throughput': 22, 'ticks': 12, 'failure': 0, 'recovery': 0.3, 'seed': 2698, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2699(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 12, 'demand': 74, 'throughput': 4, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 2699, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2700(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 42, 'demand': 23, 'throughput': 18, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 2700, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2701(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 5, 'demand': 37, 'throughput': 13, 'ticks': 8, 'failure': 0.1, 'recovery': 0, 'seed': 2701, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2702(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 6, 'demand': 124, 'throughput': 40, 'ticks': 5, 'failure': 1, 'recovery': 0, 'seed': 2702, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2703(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 2, 'demand': 128, 'throughput': 39, 'ticks': 2, 'failure': 0.5, 'recovery': 0.3, 'seed': 2703, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2704(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 3, 'demand': 60, 'throughput': 28, 'ticks': 8, 'failure': 1, 'recovery': 0, 'seed': 2704, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2705(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 14, 'demand': 136, 'throughput': 8, 'ticks': 5, 'failure': 0.5, 'recovery': 0, 'seed': 2705, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2706(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 45, 'demand': 146, 'throughput': 10, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 2706, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2707(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 4, 'demand': 36, 'throughput': 29, 'ticks': 11, 'failure': 0.5, 'recovery': 1, 'seed': 2707, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2708(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 4, 'demand': 145, 'throughput': 32, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 2708, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2709(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 26, 'demand': 36, 'throughput': 16, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 2709, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2710(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 17, 'demand': 17, 'throughput': 1, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 2710, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2711(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 1, 'demand': 92, 'throughput': 31, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 2711, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2712(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 4, 'demand': 8, 'throughput': 28, 'ticks': 7, 'failure': 0, 'recovery': 0.3, 'seed': 2712, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2713(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 5, 'demand': 94, 'throughput': 13, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 2713, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2714(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 9, 'demand': 22, 'throughput': 9, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 2714, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2715(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 19, 'demand': 7, 'throughput': 10, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 2715, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2716(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 8, 'demand': 134, 'throughput': 36, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 2716, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2717(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 41, 'demand': 88, 'throughput': 12, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 2717, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2718(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 22, 'demand': 69, 'throughput': 7, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 2718, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2719(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 40, 'demand': 117, 'throughput': 4, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 2719, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2720(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 10, 'demand': 44, 'throughput': 33, 'ticks': 10, 'failure': 0.1, 'recovery': 0, 'seed': 2720, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2721(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 1, 'demand': 139, 'throughput': 6, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 2721, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2722(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 23, 'demand': 148, 'throughput': 25, 'ticks': 12, 'failure': 0, 'recovery': 0, 'seed': 2722, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2723(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 29, 'demand': 138, 'throughput': 5, 'ticks': 11, 'failure': 1, 'recovery': 0.3, 'seed': 2723, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2724(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 4, 'demand': 51, 'throughput': 5, 'ticks': 7, 'failure': 0.1, 'recovery': 0, 'seed': 2724, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2725(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 5, 'demand': 5, 'throughput': 31, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 2725, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2726(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 1, 'demand': 48, 'throughput': 23, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 2726, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2727(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 8, 'demand': 149, 'throughput': 25, 'ticks': 11, 'failure': 0, 'recovery': 1, 'seed': 2727, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2728(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 4, 'demand': 43, 'throughput': 3, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 2728, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2729(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 4, 'demand': 1, 'throughput': 24, 'ticks': 11, 'failure': 0.1, 'recovery': 0, 'seed': 2729, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2730(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 3, 'demand': 37, 'throughput': 7, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 2730, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2731(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 20, 'demand': 119, 'throughput': 40, 'ticks': 12, 'failure': 0.5, 'recovery': 0, 'seed': 2731, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2732(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 23, 'demand': 15, 'throughput': 3, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 2732, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2733(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 22, 'demand': 73, 'throughput': 3, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 2733, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2734(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 2, 'demand': 2, 'throughput': 11, 'ticks': 5, 'failure': 0, 'recovery': 1, 'seed': 2734, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2735(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 7, 'demand': 101, 'throughput': 20, 'ticks': 7, 'failure': 0, 'recovery': 0.3, 'seed': 2735, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2736(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 4, 'demand': 140, 'throughput': 3, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 2736, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2737(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 35, 'demand': 48, 'throughput': 25, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 2737, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2738(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 7, 'demand': 88, 'throughput': 8, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 2738, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2739(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 1, 'demand': 7, 'throughput': 28, 'ticks': 9, 'failure': 1, 'recovery': 1, 'seed': 2739, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2740(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 1, 'demand': 142, 'throughput': 32, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 2740, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2741(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 11, 'demand': 145, 'throughput': 10, 'ticks': 8, 'failure': 0.1, 'recovery': 0.3, 'seed': 2741, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2742(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 1, 'demand': 66, 'throughput': 11, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 2742, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2743(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 2, 'demand': 84, 'throughput': 10, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 2743, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2744(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 16, 'demand': 41, 'throughput': 15, 'ticks': 2, 'failure': 0.5, 'recovery': 0.3, 'seed': 2744, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2745(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 94, 'throughput': 21, 'ticks': 5, 'failure': 0.5, 'recovery': 0, 'seed': 2745, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2746(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 7, 'demand': 83, 'throughput': 8, 'ticks': 8, 'failure': 0, 'recovery': 0.3, 'seed': 2746, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2747(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 2, 'demand': 64, 'throughput': 29, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 2747, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2748(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 10, 'demand': 45, 'throughput': 39, 'ticks': 8, 'failure': 1, 'recovery': 0, 'seed': 2748, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2749(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 31, 'demand': 42, 'throughput': 40, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 2749, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2750(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 6, 'demand': 104, 'throughput': 1, 'ticks': 11, 'failure': 1, 'recovery': 0, 'seed': 2750, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2751(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 4, 'demand': 129, 'throughput': 21, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 2751, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2752(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 4, 'demand': 16, 'throughput': 1, 'ticks': 9, 'failure': 1, 'recovery': 1, 'seed': 2752, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2753(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 10, 'demand': 132, 'throughput': 21, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 2753, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2754(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 20, 'demand': 51, 'throughput': 40, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 2754, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2755(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 6, 'demand': 56, 'throughput': 3, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 2755, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2756(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 11, 'demand': 106, 'throughput': 14, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 2756, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2757(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 3, 'demand': 120, 'throughput': 16, 'ticks': 6, 'failure': 0.1, 'recovery': 0.3, 'seed': 2757, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2758(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 1, 'demand': 91, 'throughput': 16, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 2758, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2759(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 8, 'demand': 36, 'throughput': 27, 'ticks': 2, 'failure': 0.5, 'recovery': 1, 'seed': 2759, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2760(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 17, 'demand': 128, 'throughput': 10, 'ticks': 3, 'failure': 0, 'recovery': 1, 'seed': 2760, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2761(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 15, 'demand': 73, 'throughput': 20, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 2761, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2762(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 3, 'demand': 26, 'throughput': 33, 'ticks': 7, 'failure': 0.1, 'recovery': 1, 'seed': 2762, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2763(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 6, 'demand': 127, 'throughput': 32, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 2763, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2764(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 3, 'demand': 37, 'throughput': 29, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 2764, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2765(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 1, 'demand': 109, 'throughput': 33, 'ticks': 3, 'failure': 0.5, 'recovery': 0, 'seed': 2765, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2766(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 3, 'demand': 78, 'throughput': 38, 'ticks': 5, 'failure': 0.1, 'recovery': 0, 'seed': 2766, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2767(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 9, 'demand': 11, 'throughput': 19, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 2767, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2768(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 1, 'demand': 50, 'throughput': 1, 'ticks': 7, 'failure': 0.5, 'recovery': 0, 'seed': 2768, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2769(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 17, 'demand': 103, 'throughput': 11, 'ticks': 12, 'failure': 0.1, 'recovery': 0, 'seed': 2769, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2770(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 3, 'demand': 147, 'throughput': 35, 'ticks': 8, 'failure': 0, 'recovery': 1, 'seed': 2770, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2771(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 3, 'demand': 10, 'throughput': 15, 'ticks': 7, 'failure': 0.5, 'recovery': 1, 'seed': 2771, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2772(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 4, 'demand': 93, 'throughput': 34, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 2772, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2773(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 31, 'demand': 81, 'throughput': 25, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 2773, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2774(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 2, 'demand': 2, 'throughput': 4, 'ticks': 3, 'failure': 0.5, 'recovery': 0.3, 'seed': 2774, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2775(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 6, 'demand': 49, 'throughput': 34, 'ticks': 11, 'failure': 0, 'recovery': 0.3, 'seed': 2775, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2776(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 12, 'demand': 18, 'throughput': 32, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 2776, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2777(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 11, 'demand': 116, 'throughput': 6, 'ticks': 4, 'failure': 0.5, 'recovery': 0.3, 'seed': 2777, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2778(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 16, 'demand': 149, 'throughput': 31, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 2778, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2779(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 5, 'demand': 111, 'throughput': 30, 'ticks': 5, 'failure': 0.1, 'recovery': 1, 'seed': 2779, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2780(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 3, 'demand': 148, 'throughput': 33, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 2780, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2781(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 3, 'demand': 2, 'throughput': 40, 'ticks': 4, 'failure': 0.5, 'recovery': 0.3, 'seed': 2781, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2782(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 5, 'demand': 136, 'throughput': 34, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 2782, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2783(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 10, 'demand': 109, 'throughput': 14, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 2783, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2784(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 13, 'demand': 34, 'throughput': 12, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 2784, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2785(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 2, 'demand': 19, 'throughput': 33, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 2785, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2786(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 2, 'demand': 96, 'throughput': 40, 'ticks': 11, 'failure': 0.5, 'recovery': 0.3, 'seed': 2786, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2787(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 10, 'demand': 8, 'throughput': 2, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 2787, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2788(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 6, 'demand': 121, 'throughput': 24, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 2788, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2789(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 48, 'demand': 21, 'throughput': 6, 'ticks': 1, 'failure': 0.5, 'recovery': 0, 'seed': 2789, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2790(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 21, 'demand': 27, 'throughput': 1, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 2790, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2791(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 2, 'demand': 94, 'throughput': 13, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 2791, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2792(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 6, 'demand': 49, 'throughput': 9, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 2792, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2793(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 10, 'demand': 75, 'throughput': 14, 'ticks': 6, 'failure': 0.1, 'recovery': 0, 'seed': 2793, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2794(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 5, 'demand': 70, 'throughput': 35, 'ticks': 7, 'failure': 1, 'recovery': 0.3, 'seed': 2794, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2795(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 11, 'demand': 0, 'throughput': 4, 'ticks': 8, 'failure': 1, 'recovery': 1, 'seed': 2795, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2796(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 8, 'demand': 31, 'throughput': 21, 'ticks': 10, 'failure': 1, 'recovery': 0, 'seed': 2796, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2797(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 7, 'demand': 26, 'throughput': 33, 'ticks': 6, 'failure': 0, 'recovery': 0, 'seed': 2797, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2798(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 3, 'demand': 60, 'throughput': 34, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 2798, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_2799(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 6, 'demand': 125, 'throughput': 24, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 2799, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

