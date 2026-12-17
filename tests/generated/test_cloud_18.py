"""Generated capacity and accounting benchmark cases."""
import unittest
from engine import simulate

class CloudBenchmarks(unittest.TestCase):
    def test_case_3600(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 14, 'demand': 135, 'throughput': 40, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 3600, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3601(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 10, 'demand': 102, 'throughput': 25, 'ticks': 12, 'failure': 0.5, 'recovery': 0.3, 'seed': 3601, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3602(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 1, 'demand': 4, 'throughput': 28, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 3602, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3603(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 2, 'demand': 81, 'throughput': 37, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 3603, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3604(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 50, 'demand': 102, 'throughput': 16, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 3604, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3605(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 21, 'throughput': 1, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 3605, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3606(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 5, 'demand': 85, 'throughput': 15, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 3606, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3607(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 107, 'throughput': 40, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 3607, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3608(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 2, 'demand': 66, 'throughput': 21, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 3608, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3609(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 21, 'demand': 144, 'throughput': 36, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 3609, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3610(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 6, 'demand': 22, 'throughput': 1, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 3610, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3611(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 17, 'demand': 35, 'throughput': 7, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 3611, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3612(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 5, 'demand': 104, 'throughput': 11, 'ticks': 12, 'failure': 0, 'recovery': 0, 'seed': 3612, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3613(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 2, 'demand': 53, 'throughput': 21, 'ticks': 6, 'failure': 0, 'recovery': 0.3, 'seed': 3613, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3614(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 45, 'throughput': 35, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 3614, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3615(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 3, 'demand': 93, 'throughput': 30, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 3615, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3616(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 11, 'demand': 29, 'throughput': 10, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 3616, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3617(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 4, 'demand': 4, 'throughput': 9, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 3617, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3618(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 19, 'demand': 41, 'throughput': 40, 'ticks': 11, 'failure': 1, 'recovery': 0, 'seed': 3618, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3619(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 22, 'demand': 108, 'throughput': 39, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 3619, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3620(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 6, 'demand': 34, 'throughput': 35, 'ticks': 1, 'failure': 0, 'recovery': 0, 'seed': 3620, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3621(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 6, 'demand': 50, 'throughput': 40, 'ticks': 4, 'failure': 0.5, 'recovery': 0.3, 'seed': 3621, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3622(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 21, 'demand': 116, 'throughput': 20, 'ticks': 1, 'failure': 1, 'recovery': 1, 'seed': 3622, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3623(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 6, 'demand': 2, 'throughput': 23, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 3623, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3624(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 19, 'demand': 13, 'throughput': 12, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 3624, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3625(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 15, 'demand': 26, 'throughput': 18, 'ticks': 1, 'failure': 1, 'recovery': 0, 'seed': 3625, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3626(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 8, 'demand': 27, 'throughput': 29, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 3626, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3627(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 38, 'demand': 62, 'throughput': 35, 'ticks': 12, 'failure': 0.5, 'recovery': 0, 'seed': 3627, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3628(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 9, 'demand': 135, 'throughput': 32, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 3628, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3629(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 44, 'demand': 93, 'throughput': 3, 'ticks': 5, 'failure': 1, 'recovery': 1, 'seed': 3629, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3630(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 24, 'demand': 57, 'throughput': 5, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 3630, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3631(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 6, 'demand': 93, 'throughput': 16, 'ticks': 11, 'failure': 0, 'recovery': 0, 'seed': 3631, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3632(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 8, 'demand': 65, 'throughput': 7, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 3632, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3633(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 40, 'demand': 85, 'throughput': 32, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 3633, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3634(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 24, 'demand': 24, 'throughput': 30, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 3634, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3635(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 6, 'demand': 44, 'throughput': 8, 'ticks': 9, 'failure': 0, 'recovery': 1, 'seed': 3635, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3636(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 1, 'demand': 62, 'throughput': 5, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 3636, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3637(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 19, 'demand': 6, 'throughput': 11, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 3637, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3638(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 7, 'demand': 61, 'throughput': 5, 'ticks': 11, 'failure': 0.5, 'recovery': 0.3, 'seed': 3638, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3639(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 3, 'demand': 25, 'throughput': 39, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 3639, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3640(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 16, 'demand': 56, 'throughput': 30, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 3640, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3641(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 28, 'throughput': 40, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 3641, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3642(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 18, 'demand': 39, 'throughput': 39, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 3642, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3643(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 14, 'demand': 99, 'throughput': 22, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 3643, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3644(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 3, 'demand': 30, 'throughput': 33, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 3644, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3645(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 2, 'demand': 57, 'throughput': 4, 'ticks': 9, 'failure': 0.1, 'recovery': 1, 'seed': 3645, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3646(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 2, 'demand': 136, 'throughput': 16, 'ticks': 2, 'failure': 0.5, 'recovery': 1, 'seed': 3646, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3647(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 23, 'demand': 53, 'throughput': 27, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 3647, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3648(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 36, 'demand': 135, 'throughput': 13, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 3648, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3649(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 16, 'demand': 146, 'throughput': 38, 'ticks': 12, 'failure': 0, 'recovery': 1, 'seed': 3649, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3650(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 5, 'demand': 140, 'throughput': 13, 'ticks': 3, 'failure': 0, 'recovery': 1, 'seed': 3650, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3651(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 7, 'demand': 147, 'throughput': 30, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 3651, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3652(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 45, 'demand': 116, 'throughput': 27, 'ticks': 5, 'failure': 0.5, 'recovery': 0.3, 'seed': 3652, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3653(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 13, 'throughput': 11, 'ticks': 5, 'failure': 0, 'recovery': 0, 'seed': 3653, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3654(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 1, 'demand': 73, 'throughput': 10, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 3654, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3655(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 28, 'demand': 26, 'throughput': 29, 'ticks': 5, 'failure': 0.1, 'recovery': 1, 'seed': 3655, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3656(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 7, 'demand': 138, 'throughput': 39, 'ticks': 1, 'failure': 0, 'recovery': 0, 'seed': 3656, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3657(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 35, 'demand': 126, 'throughput': 4, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 3657, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3658(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 5, 'demand': 85, 'throughput': 7, 'ticks': 7, 'failure': 0.1, 'recovery': 0.3, 'seed': 3658, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3659(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 2, 'demand': 104, 'throughput': 40, 'ticks': 10, 'failure': 0.5, 'recovery': 1, 'seed': 3659, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3660(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 15, 'demand': 3, 'throughput': 21, 'ticks': 4, 'failure': 0.1, 'recovery': 0.3, 'seed': 3660, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3661(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 17, 'demand': 146, 'throughput': 33, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 3661, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3662(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 13, 'demand': 17, 'throughput': 24, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 3662, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3663(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 6, 'demand': 73, 'throughput': 5, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 3663, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3664(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 2, 'demand': 142, 'throughput': 4, 'ticks': 6, 'failure': 0, 'recovery': 0, 'seed': 3664, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3665(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 32, 'demand': 22, 'throughput': 19, 'ticks': 1, 'failure': 0, 'recovery': 1, 'seed': 3665, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3666(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 37, 'demand': 3, 'throughput': 11, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 3666, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3667(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 21, 'demand': 37, 'throughput': 26, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 3667, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3668(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 8, 'demand': 72, 'throughput': 9, 'ticks': 9, 'failure': 0.1, 'recovery': 0, 'seed': 3668, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3669(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 7, 'demand': 50, 'throughput': 10, 'ticks': 12, 'failure': 0, 'recovery': 0, 'seed': 3669, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3670(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 40, 'demand': 82, 'throughput': 13, 'ticks': 1, 'failure': 0, 'recovery': 0.3, 'seed': 3670, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3671(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 50, 'demand': 130, 'throughput': 17, 'ticks': 9, 'failure': 0.1, 'recovery': 0, 'seed': 3671, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3672(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 12, 'demand': 137, 'throughput': 31, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 3672, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3673(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 4, 'demand': 2, 'throughput': 26, 'ticks': 10, 'failure': 0.5, 'recovery': 1, 'seed': 3673, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3674(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 9, 'demand': 57, 'throughput': 16, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 3674, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3675(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 13, 'demand': 92, 'throughput': 27, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 3675, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3676(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 4, 'demand': 74, 'throughput': 15, 'ticks': 7, 'failure': 0.5, 'recovery': 1, 'seed': 3676, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3677(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 7, 'demand': 67, 'throughput': 2, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 3677, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3678(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 40, 'demand': 16, 'throughput': 26, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 3678, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3679(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 8, 'demand': 13, 'throughput': 14, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 3679, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3680(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 50, 'demand': 137, 'throughput': 19, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 3680, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3681(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 4, 'demand': 10, 'throughput': 16, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 3681, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3682(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 1, 'demand': 80, 'throughput': 2, 'ticks': 1, 'failure': 0, 'recovery': 1, 'seed': 3682, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3683(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 15, 'demand': 57, 'throughput': 34, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 3683, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3684(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 12, 'demand': 54, 'throughput': 22, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 3684, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3685(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 6, 'demand': 138, 'throughput': 13, 'ticks': 10, 'failure': 1, 'recovery': 1, 'seed': 3685, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3686(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 26, 'demand': 27, 'throughput': 18, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 3686, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3687(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 131, 'throughput': 35, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 3687, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3688(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 22, 'demand': 37, 'throughput': 25, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 3688, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3689(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 1, 'demand': 144, 'throughput': 2, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 3689, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3690(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 18, 'demand': 38, 'throughput': 30, 'ticks': 2, 'failure': 0.5, 'recovery': 0.3, 'seed': 3690, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3691(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 13, 'demand': 112, 'throughput': 21, 'ticks': 11, 'failure': 0, 'recovery': 1, 'seed': 3691, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3692(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 8, 'demand': 100, 'throughput': 24, 'ticks': 9, 'failure': 1, 'recovery': 1, 'seed': 3692, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3693(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 2, 'demand': 57, 'throughput': 12, 'ticks': 4, 'failure': 1, 'recovery': 1, 'seed': 3693, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3694(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 5, 'demand': 25, 'throughput': 37, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 3694, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3695(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 9, 'demand': 148, 'throughput': 22, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3695, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3696(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 5, 'demand': 90, 'throughput': 15, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 3696, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3697(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 9, 'demand': 29, 'throughput': 34, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 3697, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3698(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 10, 'throughput': 1, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 3698, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3699(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 4, 'demand': 110, 'throughput': 11, 'ticks': 8, 'failure': 1, 'recovery': 1, 'seed': 3699, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3700(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 37, 'demand': 109, 'throughput': 16, 'ticks': 8, 'failure': 0.1, 'recovery': 0.3, 'seed': 3700, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3701(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 1, 'demand': 103, 'throughput': 9, 'ticks': 3, 'failure': 0.1, 'recovery': 0.3, 'seed': 3701, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3702(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 1, 'demand': 78, 'throughput': 1, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 3702, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3703(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 3, 'demand': 146, 'throughput': 37, 'ticks': 11, 'failure': 1, 'recovery': 1, 'seed': 3703, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3704(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 26, 'demand': 32, 'throughput': 1, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 3704, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3705(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 2, 'demand': 114, 'throughput': 37, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 3705, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3706(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 6, 'demand': 102, 'throughput': 31, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 3706, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3707(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 4, 'throughput': 19, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 3707, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3708(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 17, 'demand': 59, 'throughput': 14, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 3708, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3709(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 11, 'demand': 143, 'throughput': 18, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 3709, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3710(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 4, 'demand': 93, 'throughput': 1, 'ticks': 2, 'failure': 0.5, 'recovery': 0.3, 'seed': 3710, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3711(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 1, 'demand': 23, 'throughput': 8, 'ticks': 3, 'failure': 0.5, 'recovery': 0.3, 'seed': 3711, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3712(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 56, 'demand': 21, 'throughput': 35, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 3712, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3713(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 3, 'demand': 46, 'throughput': 40, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 3713, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3714(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 4, 'demand': 103, 'throughput': 12, 'ticks': 3, 'failure': 0.1, 'recovery': 0.3, 'seed': 3714, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3715(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 5, 'demand': 118, 'throughput': 32, 'ticks': 4, 'failure': 0.1, 'recovery': 0.3, 'seed': 3715, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3716(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 13, 'demand': 95, 'throughput': 17, 'ticks': 1, 'failure': 0.5, 'recovery': 0, 'seed': 3716, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3717(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 19, 'demand': 10, 'throughput': 40, 'ticks': 7, 'failure': 0.5, 'recovery': 1, 'seed': 3717, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3718(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 15, 'demand': 76, 'throughput': 33, 'ticks': 2, 'failure': 1, 'recovery': 1, 'seed': 3718, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3719(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 1, 'demand': 96, 'throughput': 39, 'ticks': 8, 'failure': 0, 'recovery': 0, 'seed': 3719, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3720(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 88, 'throughput': 20, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 3720, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3721(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 7, 'demand': 9, 'throughput': 11, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 3721, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3722(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 118, 'throughput': 21, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 3722, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3723(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 11, 'demand': 13, 'throughput': 23, 'ticks': 12, 'failure': 0, 'recovery': 0.3, 'seed': 3723, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3724(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 21, 'demand': 106, 'throughput': 23, 'ticks': 12, 'failure': 0.5, 'recovery': 0, 'seed': 3724, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3725(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 10, 'demand': 47, 'throughput': 13, 'ticks': 5, 'failure': 0, 'recovery': 0.3, 'seed': 3725, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3726(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 8, 'demand': 8, 'throughput': 39, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 3726, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3727(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 3, 'demand': 37, 'throughput': 12, 'ticks': 6, 'failure': 1, 'recovery': 1, 'seed': 3727, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3728(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 9, 'demand': 70, 'throughput': 10, 'ticks': 6, 'failure': 0.5, 'recovery': 0, 'seed': 3728, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3729(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 1, 'demand': 24, 'throughput': 6, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 3729, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3730(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 2, 'demand': 132, 'throughput': 13, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 3730, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3731(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 38, 'throughput': 11, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 3731, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3732(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 2, 'demand': 149, 'throughput': 31, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 3732, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3733(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 5, 'demand': 27, 'throughput': 8, 'ticks': 4, 'failure': 0, 'recovery': 1, 'seed': 3733, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3734(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 30, 'demand': 24, 'throughput': 18, 'ticks': 9, 'failure': 0.1, 'recovery': 1, 'seed': 3734, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3735(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 8, 'demand': 27, 'throughput': 1, 'ticks': 1, 'failure': 0, 'recovery': 0.3, 'seed': 3735, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3736(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 30, 'demand': 44, 'throughput': 6, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 3736, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3737(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 4, 'demand': 108, 'throughput': 29, 'ticks': 11, 'failure': 1, 'recovery': 0.3, 'seed': 3737, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3738(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 1, 'demand': 46, 'throughput': 29, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 3738, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3739(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 20, 'demand': 36, 'throughput': 16, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 3739, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3740(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 2, 'demand': 58, 'throughput': 15, 'ticks': 2, 'failure': 0.5, 'recovery': 0, 'seed': 3740, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3741(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 7, 'demand': 98, 'throughput': 36, 'ticks': 9, 'failure': 0, 'recovery': 1, 'seed': 3741, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3742(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 14, 'demand': 39, 'throughput': 36, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 3742, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3743(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 7, 'demand': 124, 'throughput': 15, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 3743, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3744(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 4, 'demand': 118, 'throughput': 33, 'ticks': 8, 'failure': 0.1, 'recovery': 1, 'seed': 3744, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3745(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 5, 'demand': 56, 'throughput': 29, 'ticks': 7, 'failure': 0, 'recovery': 0, 'seed': 3745, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3746(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 51, 'demand': 87, 'throughput': 14, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 3746, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3747(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 16, 'demand': 42, 'throughput': 15, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 3747, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3748(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 40, 'demand': 36, 'throughput': 24, 'ticks': 9, 'failure': 0.1, 'recovery': 0, 'seed': 3748, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3749(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 3, 'demand': 32, 'throughput': 5, 'ticks': 7, 'failure': 0, 'recovery': 0.3, 'seed': 3749, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3750(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 29, 'demand': 76, 'throughput': 27, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 3750, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3751(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 4, 'demand': 131, 'throughput': 40, 'ticks': 10, 'failure': 0.1, 'recovery': 0, 'seed': 3751, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3752(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 30, 'demand': 85, 'throughput': 2, 'ticks': 8, 'failure': 0, 'recovery': 0.3, 'seed': 3752, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3753(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 3, 'demand': 80, 'throughput': 22, 'ticks': 2, 'failure': 0.5, 'recovery': 1, 'seed': 3753, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3754(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 2, 'demand': 128, 'throughput': 16, 'ticks': 6, 'failure': 0, 'recovery': 0, 'seed': 3754, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3755(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 7, 'demand': 24, 'throughput': 33, 'ticks': 6, 'failure': 0.1, 'recovery': 0.3, 'seed': 3755, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3756(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 19, 'demand': 148, 'throughput': 22, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 3756, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3757(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 2, 'demand': 1, 'throughput': 24, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 3757, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3758(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 17, 'demand': 63, 'throughput': 5, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 3758, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3759(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 28, 'demand': 109, 'throughput': 39, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 3759, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3760(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 2, 'demand': 1, 'throughput': 21, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 3760, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3761(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 9, 'demand': 71, 'throughput': 34, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 3761, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3762(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 1, 'demand': 56, 'throughput': 39, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 3762, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3763(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 1, 'demand': 39, 'throughput': 8, 'ticks': 1, 'failure': 0.5, 'recovery': 1, 'seed': 3763, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3764(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 5, 'demand': 136, 'throughput': 26, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 3764, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3765(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 21, 'demand': 43, 'throughput': 26, 'ticks': 4, 'failure': 0.1, 'recovery': 1, 'seed': 3765, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3766(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 3, 'demand': 147, 'throughput': 28, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3766, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3767(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 22, 'demand': 150, 'throughput': 18, 'ticks': 1, 'failure': 0.5, 'recovery': 1, 'seed': 3767, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3768(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 20, 'demand': 101, 'throughput': 8, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 3768, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3769(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 16, 'demand': 131, 'throughput': 39, 'ticks': 9, 'failure': 0.1, 'recovery': 0, 'seed': 3769, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3770(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 64, 'demand': 43, 'throughput': 9, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 3770, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3771(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 2, 'demand': 137, 'throughput': 10, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 3771, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3772(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 25, 'demand': 1, 'throughput': 6, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 3772, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3773(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 4, 'demand': 32, 'throughput': 16, 'ticks': 1, 'failure': 0.5, 'recovery': 0, 'seed': 3773, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3774(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 12, 'demand': 100, 'throughput': 4, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 3774, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3775(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 20, 'demand': 56, 'throughput': 26, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 3775, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3776(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 5, 'demand': 122, 'throughput': 19, 'ticks': 7, 'failure': 0.5, 'recovery': 0.3, 'seed': 3776, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3777(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 3, 'demand': 143, 'throughput': 21, 'ticks': 8, 'failure': 0.1, 'recovery': 1, 'seed': 3777, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3778(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 6, 'demand': 88, 'throughput': 26, 'ticks': 7, 'failure': 0, 'recovery': 0, 'seed': 3778, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3779(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 1, 'demand': 10, 'throughput': 9, 'ticks': 9, 'failure': 1, 'recovery': 1, 'seed': 3779, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3780(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 2, 'demand': 79, 'throughput': 10, 'ticks': 8, 'failure': 0.1, 'recovery': 0, 'seed': 3780, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3781(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 9, 'demand': 11, 'throughput': 3, 'ticks': 6, 'failure': 0.1, 'recovery': 0, 'seed': 3781, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3782(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 20, 'demand': 44, 'throughput': 25, 'ticks': 9, 'failure': 0, 'recovery': 0, 'seed': 3782, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3783(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 6, 'throughput': 32, 'ticks': 7, 'failure': 0, 'recovery': 0, 'seed': 3783, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3784(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 1, 'demand': 41, 'throughput': 32, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 3784, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3785(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 6, 'demand': 68, 'throughput': 9, 'ticks': 10, 'failure': 0.1, 'recovery': 1, 'seed': 3785, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3786(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 9, 'demand': 107, 'throughput': 37, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 3786, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3787(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 2, 'demand': 21, 'throughput': 13, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3787, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3788(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 3, 'demand': 59, 'throughput': 4, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 3788, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3789(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 11, 'demand': 142, 'throughput': 17, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 3789, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3790(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 2, 'demand': 73, 'throughput': 6, 'ticks': 12, 'failure': 0, 'recovery': 1, 'seed': 3790, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3791(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 40, 'demand': 35, 'throughput': 16, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 3791, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3792(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 8, 'demand': 134, 'throughput': 40, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3792, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3793(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 15, 'demand': 134, 'throughput': 29, 'ticks': 3, 'failure': 0.5, 'recovery': 0, 'seed': 3793, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3794(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 3, 'demand': 90, 'throughput': 28, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 3794, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3795(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 2, 'demand': 27, 'throughput': 36, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 3795, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3796(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 5, 'demand': 134, 'throughput': 29, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 3796, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3797(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 13, 'demand': 116, 'throughput': 40, 'ticks': 3, 'failure': 0.5, 'recovery': 0, 'seed': 3797, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3798(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 10, 'demand': 99, 'throughput': 15, 'ticks': 12, 'failure': 0.1, 'recovery': 0.3, 'seed': 3798, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3799(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 2, 'demand': 112, 'throughput': 40, 'ticks': 6, 'failure': 0.1, 'recovery': 1, 'seed': 3799, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

