"""Generated capacity and accounting benchmark cases."""
import unittest
from engine import simulate

class CloudBenchmarks(unittest.TestCase):
    def test_case_3400(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 30, 'demand': 62, 'throughput': 21, 'ticks': 3, 'failure': 1, 'recovery': 0.3, 'seed': 3400, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3401(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 1, 'demand': 50, 'throughput': 8, 'ticks': 1, 'failure': 0.5, 'recovery': 1, 'seed': 3401, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3402(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 5, 'demand': 90, 'throughput': 14, 'ticks': 1, 'failure': 0.1, 'recovery': 0, 'seed': 3402, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3403(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 56, 'demand': 84, 'throughput': 28, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 3403, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3404(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 16, 'demand': 145, 'throughput': 7, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 3404, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3405(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 8, 'demand': 130, 'throughput': 14, 'ticks': 10, 'failure': 0.5, 'recovery': 0, 'seed': 3405, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3406(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 19, 'demand': 59, 'throughput': 14, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 3406, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3407(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 8, 'demand': 101, 'throughput': 33, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 3407, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3408(self):
        config = {'hosts': 2, 'slots': 1, 'replicas': 1, 'demand': 100, 'throughput': 18, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3408, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3409(self):
        config = {'hosts': 7, 'slots': 1, 'replicas': 1, 'demand': 75, 'throughput': 15, 'ticks': 8, 'failure': 1, 'recovery': 0, 'seed': 3409, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3410(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 13, 'demand': 92, 'throughput': 24, 'ticks': 1, 'failure': 0, 'recovery': 0, 'seed': 3410, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3411(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 5, 'demand': 67, 'throughput': 37, 'ticks': 6, 'failure': 0.5, 'recovery': 1, 'seed': 3411, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3412(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 1, 'demand': 71, 'throughput': 31, 'ticks': 9, 'failure': 0, 'recovery': 1, 'seed': 3412, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3413(self):
        config = {'hosts': 3, 'slots': 1, 'replicas': 1, 'demand': 60, 'throughput': 35, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 3413, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3414(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 3, 'demand': 40, 'throughput': 2, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 3414, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3415(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 37, 'demand': 46, 'throughput': 5, 'ticks': 11, 'failure': 0, 'recovery': 0, 'seed': 3415, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3416(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 4, 'demand': 14, 'throughput': 28, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 3416, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3417(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 19, 'demand': 92, 'throughput': 6, 'ticks': 8, 'failure': 0, 'recovery': 0, 'seed': 3417, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3418(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 22, 'demand': 69, 'throughput': 7, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 3418, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3419(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 2, 'demand': 117, 'throughput': 12, 'ticks': 5, 'failure': 0.1, 'recovery': 0, 'seed': 3419, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3420(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 31, 'demand': 143, 'throughput': 18, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 3420, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3421(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 23, 'demand': 102, 'throughput': 27, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 3421, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3422(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 29, 'demand': 11, 'throughput': 15, 'ticks': 4, 'failure': 0.5, 'recovery': 1, 'seed': 3422, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3423(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 12, 'demand': 32, 'throughput': 19, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 3423, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3424(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 21, 'demand': 43, 'throughput': 37, 'ticks': 5, 'failure': 0.1, 'recovery': 1, 'seed': 3424, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3425(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 12, 'demand': 150, 'throughput': 21, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3425, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3426(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 30, 'demand': 46, 'throughput': 24, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 3426, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3427(self):
        config = {'hosts': 6, 'slots': 6, 'replicas': 6, 'demand': 102, 'throughput': 15, 'ticks': 1, 'failure': 0.1, 'recovery': 1, 'seed': 3427, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3428(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 3, 'demand': 50, 'throughput': 15, 'ticks': 2, 'failure': 0.1, 'recovery': 1, 'seed': 3428, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3429(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 6, 'demand': 142, 'throughput': 27, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 3429, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3430(self):
        config = {'hosts': 1, 'slots': 7, 'replicas': 2, 'demand': 2, 'throughput': 39, 'ticks': 3, 'failure': 0.5, 'recovery': 0, 'seed': 3430, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3431(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 7, 'demand': 51, 'throughput': 24, 'ticks': 11, 'failure': 0.1, 'recovery': 1, 'seed': 3431, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3432(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 7, 'demand': 146, 'throughput': 18, 'ticks': 6, 'failure': 0.1, 'recovery': 0, 'seed': 3432, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3433(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 3, 'demand': 46, 'throughput': 7, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 3433, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3434(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 3, 'demand': 124, 'throughput': 14, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 3434, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3435(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 41, 'demand': 53, 'throughput': 11, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 3435, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3436(self):
        config = {'hosts': 4, 'slots': 8, 'replicas': 7, 'demand': 1, 'throughput': 31, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 3436, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3437(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 13, 'demand': 121, 'throughput': 27, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 3437, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3438(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 18, 'demand': 75, 'throughput': 8, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 3438, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3439(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 8, 'demand': 41, 'throughput': 1, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 3439, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3440(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 35, 'demand': 122, 'throughput': 39, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 3440, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3441(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 17, 'demand': 123, 'throughput': 15, 'ticks': 12, 'failure': 0.5, 'recovery': 0.3, 'seed': 3441, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3442(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 5, 'demand': 80, 'throughput': 9, 'ticks': 10, 'failure': 0.5, 'recovery': 1, 'seed': 3442, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3443(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 3, 'demand': 36, 'throughput': 5, 'ticks': 12, 'failure': 1, 'recovery': 1, 'seed': 3443, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3444(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 12, 'demand': 40, 'throughput': 8, 'ticks': 2, 'failure': 0.1, 'recovery': 0.3, 'seed': 3444, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3445(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 3, 'demand': 47, 'throughput': 26, 'ticks': 4, 'failure': 1, 'recovery': 1, 'seed': 3445, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3446(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 5, 'demand': 147, 'throughput': 6, 'ticks': 2, 'failure': 0, 'recovery': 0.3, 'seed': 3446, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3447(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 3, 'demand': 31, 'throughput': 31, 'ticks': 4, 'failure': 0.5, 'recovery': 0, 'seed': 3447, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3448(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 30, 'demand': 40, 'throughput': 36, 'ticks': 4, 'failure': 0.1, 'recovery': 1, 'seed': 3448, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3449(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 6, 'demand': 121, 'throughput': 26, 'ticks': 11, 'failure': 0.1, 'recovery': 0.3, 'seed': 3449, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3450(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 1, 'demand': 6, 'throughput': 27, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 3450, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3451(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 2, 'demand': 45, 'throughput': 36, 'ticks': 2, 'failure': 1, 'recovery': 0.3, 'seed': 3451, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3452(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 23, 'demand': 2, 'throughput': 8, 'ticks': 1, 'failure': 0.5, 'recovery': 0.3, 'seed': 3452, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3453(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 6, 'demand': 108, 'throughput': 12, 'ticks': 6, 'failure': 0, 'recovery': 0.3, 'seed': 3453, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3454(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 17, 'demand': 138, 'throughput': 22, 'ticks': 10, 'failure': 0, 'recovery': 0, 'seed': 3454, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3455(self):
        config = {'hosts': 3, 'slots': 4, 'replicas': 1, 'demand': 60, 'throughput': 25, 'ticks': 12, 'failure': 0.5, 'recovery': 0.3, 'seed': 3455, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3456(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 15, 'demand': 74, 'throughput': 36, 'ticks': 4, 'failure': 0.1, 'recovery': 0, 'seed': 3456, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3457(self):
        config = {'hosts': 1, 'slots': 4, 'replicas': 3, 'demand': 76, 'throughput': 27, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 3457, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3458(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 30, 'demand': 32, 'throughput': 30, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 3458, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3459(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 6, 'demand': 51, 'throughput': 6, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 3459, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3460(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 3, 'demand': 125, 'throughput': 29, 'ticks': 7, 'failure': 0.1, 'recovery': 1, 'seed': 3460, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3461(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 3, 'demand': 118, 'throughput': 21, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 3461, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3462(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 16, 'demand': 33, 'throughput': 35, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 3462, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3463(self):
        config = {'hosts': 8, 'slots': 5, 'replicas': 34, 'demand': 65, 'throughput': 35, 'ticks': 3, 'failure': 1, 'recovery': 0.3, 'seed': 3463, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3464(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 7, 'demand': 75, 'throughput': 21, 'ticks': 4, 'failure': 0, 'recovery': 0.3, 'seed': 3464, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3465(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 14, 'demand': 27, 'throughput': 2, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 3465, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3466(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 4, 'demand': 10, 'throughput': 23, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 3466, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3467(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 26, 'demand': 38, 'throughput': 30, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 3467, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3468(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 32, 'demand': 91, 'throughput': 9, 'ticks': 11, 'failure': 0, 'recovery': 0, 'seed': 3468, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3469(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 142, 'throughput': 37, 'ticks': 2, 'failure': 0, 'recovery': 0, 'seed': 3469, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3470(self):
        config = {'hosts': 8, 'slots': 6, 'replicas': 17, 'demand': 103, 'throughput': 11, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 3470, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3471(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 7, 'demand': 106, 'throughput': 14, 'ticks': 6, 'failure': 0.5, 'recovery': 1, 'seed': 3471, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3472(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 11, 'demand': 137, 'throughput': 17, 'ticks': 7, 'failure': 1, 'recovery': 0.3, 'seed': 3472, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3473(self):
        config = {'hosts': 3, 'slots': 2, 'replicas': 5, 'demand': 25, 'throughput': 27, 'ticks': 12, 'failure': 0.5, 'recovery': 0.3, 'seed': 3473, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3474(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 2, 'demand': 99, 'throughput': 26, 'ticks': 8, 'failure': 0.1, 'recovery': 0, 'seed': 3474, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3475(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 14, 'demand': 147, 'throughput': 20, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 3475, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3476(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 8, 'demand': 108, 'throughput': 15, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 3476, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3477(self):
        config = {'hosts': 7, 'slots': 8, 'replicas': 18, 'demand': 8, 'throughput': 38, 'ticks': 11, 'failure': 0.5, 'recovery': 0, 'seed': 3477, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3478(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 11, 'demand': 117, 'throughput': 33, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 3478, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3479(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 15, 'demand': 20, 'throughput': 16, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 3479, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3480(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 2, 'demand': 107, 'throughput': 1, 'ticks': 5, 'failure': 1, 'recovery': 0, 'seed': 3480, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3481(self):
        config = {'hosts': 8, 'slots': 1, 'replicas': 5, 'demand': 18, 'throughput': 17, 'ticks': 1, 'failure': 0, 'recovery': 1, 'seed': 3481, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3482(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 9, 'demand': 70, 'throughput': 9, 'ticks': 6, 'failure': 1, 'recovery': 1, 'seed': 3482, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3483(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 2, 'demand': 1, 'throughput': 35, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 3483, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3484(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 6, 'demand': 20, 'throughput': 9, 'ticks': 3, 'failure': 0, 'recovery': 1, 'seed': 3484, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3485(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 5, 'demand': 125, 'throughput': 39, 'ticks': 5, 'failure': 1, 'recovery': 1, 'seed': 3485, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3486(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 1, 'demand': 54, 'throughput': 13, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 3486, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3487(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 85, 'throughput': 1, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 3487, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3488(self):
        config = {'hosts': 4, 'slots': 3, 'replicas': 11, 'demand': 143, 'throughput': 20, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 3488, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3489(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 12, 'demand': 68, 'throughput': 7, 'ticks': 11, 'failure': 1, 'recovery': 1, 'seed': 3489, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3490(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 23, 'demand': 24, 'throughput': 37, 'ticks': 12, 'failure': 0.1, 'recovery': 1, 'seed': 3490, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3491(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 5, 'demand': 27, 'throughput': 27, 'ticks': 7, 'failure': 0.1, 'recovery': 0.3, 'seed': 3491, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3492(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 26, 'demand': 64, 'throughput': 34, 'ticks': 1, 'failure': 0.1, 'recovery': 0.3, 'seed': 3492, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3493(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 11, 'demand': 23, 'throughput': 39, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 3493, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3494(self):
        config = {'hosts': 2, 'slots': 2, 'replicas': 4, 'demand': 42, 'throughput': 14, 'ticks': 9, 'failure': 0.5, 'recovery': 0, 'seed': 3494, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3495(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 49, 'demand': 97, 'throughput': 7, 'ticks': 7, 'failure': 0, 'recovery': 1, 'seed': 3495, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3496(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 10, 'demand': 78, 'throughput': 39, 'ticks': 8, 'failure': 0, 'recovery': 0, 'seed': 3496, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3497(self):
        config = {'hosts': 8, 'slots': 7, 'replicas': 32, 'demand': 59, 'throughput': 34, 'ticks': 8, 'failure': 0.5, 'recovery': 1, 'seed': 3497, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3498(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 6, 'demand': 100, 'throughput': 30, 'ticks': 6, 'failure': 1, 'recovery': 0, 'seed': 3498, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3499(self):
        config = {'hosts': 8, 'slots': 3, 'replicas': 9, 'demand': 138, 'throughput': 26, 'ticks': 2, 'failure': 0, 'recovery': 1, 'seed': 3499, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3500(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 2, 'demand': 64, 'throughput': 33, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 3500, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3501(self):
        config = {'hosts': 4, 'slots': 2, 'replicas': 6, 'demand': 112, 'throughput': 37, 'ticks': 2, 'failure': 1, 'recovery': 0, 'seed': 3501, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3502(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 4, 'demand': 69, 'throughput': 32, 'ticks': 10, 'failure': 1, 'recovery': 1, 'seed': 3502, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3503(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 16, 'demand': 61, 'throughput': 37, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 3503, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3504(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 1, 'demand': 137, 'throughput': 25, 'ticks': 5, 'failure': 0.1, 'recovery': 1, 'seed': 3504, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3505(self):
        config = {'hosts': 4, 'slots': 1, 'replicas': 1, 'demand': 26, 'throughput': 33, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 3505, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3506(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 3, 'demand': 98, 'throughput': 33, 'ticks': 11, 'failure': 0, 'recovery': 0, 'seed': 3506, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3507(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 7, 'demand': 59, 'throughput': 4, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 3507, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3508(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 7, 'demand': 87, 'throughput': 16, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 3508, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3509(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 8, 'demand': 72, 'throughput': 12, 'ticks': 9, 'failure': 0.5, 'recovery': 0.3, 'seed': 3509, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3510(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 11, 'demand': 145, 'throughput': 40, 'ticks': 9, 'failure': 1, 'recovery': 0, 'seed': 3510, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3511(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 3, 'demand': 108, 'throughput': 29, 'ticks': 11, 'failure': 0.5, 'recovery': 0.3, 'seed': 3511, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3512(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 14, 'demand': 134, 'throughput': 32, 'ticks': 12, 'failure': 0.5, 'recovery': 1, 'seed': 3512, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3513(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 16, 'demand': 10, 'throughput': 18, 'ticks': 3, 'failure': 0.1, 'recovery': 1, 'seed': 3513, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3514(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 5, 'demand': 119, 'throughput': 40, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 3514, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3515(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 137, 'throughput': 38, 'ticks': 7, 'failure': 0, 'recovery': 0, 'seed': 3515, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3516(self):
        config = {'hosts': 3, 'slots': 7, 'replicas': 18, 'demand': 121, 'throughput': 1, 'ticks': 3, 'failure': 0.5, 'recovery': 0.3, 'seed': 3516, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3517(self):
        config = {'hosts': 5, 'slots': 6, 'replicas': 13, 'demand': 26, 'throughput': 34, 'ticks': 2, 'failure': 1, 'recovery': 1, 'seed': 3517, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3518(self):
        config = {'hosts': 6, 'slots': 3, 'replicas': 10, 'demand': 149, 'throughput': 4, 'ticks': 5, 'failure': 0.1, 'recovery': 0.3, 'seed': 3518, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3519(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 1, 'demand': 61, 'throughput': 26, 'ticks': 10, 'failure': 0, 'recovery': 1, 'seed': 3519, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3520(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 11, 'demand': 52, 'throughput': 27, 'ticks': 7, 'failure': 1, 'recovery': 0, 'seed': 3520, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3521(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 3, 'demand': 46, 'throughput': 3, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 3521, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3522(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 1, 'demand': 42, 'throughput': 25, 'ticks': 1, 'failure': 1, 'recovery': 0, 'seed': 3522, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3523(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 32, 'demand': 129, 'throughput': 2, 'ticks': 4, 'failure': 0.1, 'recovery': 0.3, 'seed': 3523, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3524(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 2, 'demand': 49, 'throughput': 19, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 3524, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3525(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 11, 'demand': 20, 'throughput': 33, 'ticks': 2, 'failure': 0, 'recovery': 1, 'seed': 3525, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3526(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 22, 'demand': 149, 'throughput': 38, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 3526, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3527(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 56, 'demand': 78, 'throughput': 18, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 3527, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3528(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 10, 'demand': 111, 'throughput': 21, 'ticks': 3, 'failure': 0, 'recovery': 1, 'seed': 3528, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3529(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 14, 'demand': 112, 'throughput': 39, 'ticks': 3, 'failure': 0, 'recovery': 0, 'seed': 3529, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3530(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 14, 'demand': 82, 'throughput': 7, 'ticks': 12, 'failure': 0, 'recovery': 0.3, 'seed': 3530, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3531(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 16, 'demand': 48, 'throughput': 32, 'ticks': 8, 'failure': 0.5, 'recovery': 1, 'seed': 3531, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3532(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 6, 'demand': 55, 'throughput': 2, 'ticks': 4, 'failure': 0.5, 'recovery': 1, 'seed': 3532, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3533(self):
        config = {'hosts': 1, 'slots': 5, 'replicas': 1, 'demand': 40, 'throughput': 12, 'ticks': 11, 'failure': 1, 'recovery': 0, 'seed': 3533, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3534(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 6, 'demand': 4, 'throughput': 12, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 3534, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3535(self):
        config = {'hosts': 2, 'slots': 7, 'replicas': 9, 'demand': 109, 'throughput': 3, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 3535, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3536(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 9, 'demand': 25, 'throughput': 33, 'ticks': 7, 'failure': 0.5, 'recovery': 0, 'seed': 3536, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3537(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 140, 'throughput': 31, 'ticks': 8, 'failure': 0.5, 'recovery': 0, 'seed': 3537, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3538(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 8, 'demand': 122, 'throughput': 17, 'ticks': 10, 'failure': 0.5, 'recovery': 1, 'seed': 3538, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3539(self):
        config = {'hosts': 6, 'slots': 4, 'replicas': 12, 'demand': 46, 'throughput': 12, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 3539, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3540(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 8, 'demand': 45, 'throughput': 29, 'ticks': 2, 'failure': 0.1, 'recovery': 0, 'seed': 3540, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3541(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 8, 'demand': 128, 'throughput': 32, 'ticks': 5, 'failure': 0, 'recovery': 0, 'seed': 3541, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3542(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 4, 'demand': 38, 'throughput': 33, 'ticks': 8, 'failure': 0, 'recovery': 1, 'seed': 3542, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3543(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 6, 'demand': 15, 'throughput': 8, 'ticks': 3, 'failure': 0.1, 'recovery': 0, 'seed': 3543, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3544(self):
        config = {'hosts': 5, 'slots': 5, 'replicas': 8, 'demand': 125, 'throughput': 7, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 3544, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3545(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 3, 'demand': 7, 'throughput': 24, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 3545, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3546(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 1, 'demand': 43, 'throughput': 35, 'ticks': 10, 'failure': 1, 'recovery': 0.3, 'seed': 3546, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3547(self):
        config = {'hosts': 2, 'slots': 6, 'replicas': 11, 'demand': 6, 'throughput': 9, 'ticks': 4, 'failure': 1, 'recovery': 0.3, 'seed': 3547, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3548(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 1, 'demand': 90, 'throughput': 4, 'ticks': 11, 'failure': 1, 'recovery': 1, 'seed': 3548, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3549(self):
        config = {'hosts': 8, 'slots': 2, 'replicas': 13, 'demand': 74, 'throughput': 39, 'ticks': 5, 'failure': 1, 'recovery': 1, 'seed': 3549, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3550(self):
        config = {'hosts': 7, 'slots': 6, 'replicas': 2, 'demand': 2, 'throughput': 19, 'ticks': 11, 'failure': 1, 'recovery': 1, 'seed': 3550, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3551(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 2, 'demand': 5, 'throughput': 11, 'ticks': 11, 'failure': 1, 'recovery': 0.3, 'seed': 3551, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3552(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 11, 'demand': 93, 'throughput': 39, 'ticks': 1, 'failure': 0.1, 'recovery': 0.3, 'seed': 3552, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3553(self):
        config = {'hosts': 6, 'slots': 5, 'replicas': 18, 'demand': 85, 'throughput': 30, 'ticks': 6, 'failure': 0.5, 'recovery': 0.3, 'seed': 3553, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3554(self):
        config = {'hosts': 4, 'slots': 4, 'replicas': 5, 'demand': 86, 'throughput': 8, 'ticks': 9, 'failure': 0, 'recovery': 0.3, 'seed': 3554, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3555(self):
        config = {'hosts': 5, 'slots': 4, 'replicas': 2, 'demand': 70, 'throughput': 23, 'ticks': 10, 'failure': 0, 'recovery': 0.3, 'seed': 3555, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3556(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 1, 'demand': 35, 'throughput': 2, 'ticks': 11, 'failure': 0.5, 'recovery': 0.3, 'seed': 3556, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3557(self):
        config = {'hosts': 1, 'slots': 6, 'replicas': 6, 'demand': 89, 'throughput': 21, 'ticks': 10, 'failure': 0.1, 'recovery': 0, 'seed': 3557, 'policy': 'pack', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3558(self):
        config = {'hosts': 1, 'slots': 2, 'replicas': 1, 'demand': 143, 'throughput': 16, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 3558, 'policy': 'pack', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3559(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 9, 'demand': 5, 'throughput': 21, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 3559, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3560(self):
        config = {'hosts': 5, 'slots': 3, 'replicas': 15, 'demand': 1, 'throughput': 10, 'ticks': 1, 'failure': 1, 'recovery': 0.3, 'seed': 3560, 'policy': 'pack', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3561(self):
        config = {'hosts': 2, 'slots': 8, 'replicas': 4, 'demand': 47, 'throughput': 33, 'ticks': 12, 'failure': 1, 'recovery': 0.3, 'seed': 3561, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3562(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 16, 'demand': 132, 'throughput': 30, 'ticks': 3, 'failure': 0.5, 'recovery': 1, 'seed': 3562, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3563(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 8, 'demand': 17, 'throughput': 38, 'ticks': 10, 'failure': 1, 'recovery': 1, 'seed': 3563, 'policy': 'pack', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3564(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 5, 'demand': 79, 'throughput': 30, 'ticks': 11, 'failure': 0.5, 'recovery': 0, 'seed': 3564, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3565(self):
        config = {'hosts': 7, 'slots': 3, 'replicas': 7, 'demand': 127, 'throughput': 21, 'ticks': 7, 'failure': 0.1, 'recovery': 0.3, 'seed': 3565, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3566(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 10, 'demand': 34, 'throughput': 18, 'ticks': 1, 'failure': 1, 'recovery': 0, 'seed': 3566, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3567(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 24, 'demand': 42, 'throughput': 35, 'ticks': 10, 'failure': 0.1, 'recovery': 0.3, 'seed': 3567, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3568(self):
        config = {'hosts': 6, 'slots': 1, 'replicas': 4, 'demand': 79, 'throughput': 12, 'ticks': 3, 'failure': 0, 'recovery': 0.3, 'seed': 3568, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3569(self):
        config = {'hosts': 1, 'slots': 1, 'replicas': 1, 'demand': 85, 'throughput': 13, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 3569, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3570(self):
        config = {'hosts': 2, 'slots': 4, 'replicas': 5, 'demand': 4, 'throughput': 31, 'ticks': 10, 'failure': 0.1, 'recovery': 0, 'seed': 3570, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3571(self):
        config = {'hosts': 2, 'slots': 3, 'replicas': 6, 'demand': 117, 'throughput': 20, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 3571, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3572(self):
        config = {'hosts': 8, 'slots': 8, 'replicas': 5, 'demand': 96, 'throughput': 37, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 3572, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3573(self):
        config = {'hosts': 5, 'slots': 7, 'replicas': 8, 'demand': 135, 'throughput': 25, 'ticks': 5, 'failure': 1, 'recovery': 0, 'seed': 3573, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3574(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 3, 'demand': 132, 'throughput': 5, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 3574, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3575(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 18, 'demand': 102, 'throughput': 11, 'ticks': 2, 'failure': 0, 'recovery': 1, 'seed': 3575, 'policy': 'pack', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3576(self):
        config = {'hosts': 3, 'slots': 5, 'replicas': 2, 'demand': 98, 'throughput': 1, 'ticks': 3, 'failure': 0.5, 'recovery': 0, 'seed': 3576, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3577(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 9, 'demand': 22, 'throughput': 23, 'ticks': 10, 'failure': 0.5, 'recovery': 1, 'seed': 3577, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3578(self):
        config = {'hosts': 6, 'slots': 2, 'replicas': 9, 'demand': 66, 'throughput': 5, 'ticks': 4, 'failure': 0.5, 'recovery': 1, 'seed': 3578, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3579(self):
        config = {'hosts': 3, 'slots': 6, 'replicas': 1, 'demand': 135, 'throughput': 40, 'ticks': 1, 'failure': 0.1, 'recovery': 0.3, 'seed': 3579, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3580(self):
        config = {'hosts': 6, 'slots': 7, 'replicas': 21, 'demand': 105, 'throughput': 15, 'ticks': 12, 'failure': 0, 'recovery': 1, 'seed': 3580, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3581(self):
        config = {'hosts': 3, 'slots': 8, 'replicas': 22, 'demand': 79, 'throughput': 16, 'ticks': 6, 'failure': 1, 'recovery': 0.3, 'seed': 3581, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3582(self):
        config = {'hosts': 8, 'slots': 4, 'replicas': 12, 'demand': 146, 'throughput': 26, 'ticks': 4, 'failure': 0, 'recovery': 0, 'seed': 3582, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3583(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 1, 'demand': 125, 'throughput': 27, 'ticks': 5, 'failure': 0.5, 'recovery': 1, 'seed': 3583, 'policy': 'spread', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3584(self):
        config = {'hosts': 1, 'slots': 8, 'replicas': 1, 'demand': 29, 'throughput': 33, 'ticks': 3, 'failure': 1, 'recovery': 0, 'seed': 3584, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3585(self):
        config = {'hosts': 5, 'slots': 2, 'replicas': 5, 'demand': 63, 'throughput': 26, 'ticks': 11, 'failure': 0, 'recovery': 0, 'seed': 3585, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3586(self):
        config = {'hosts': 5, 'slots': 8, 'replicas': 8, 'demand': 50, 'throughput': 34, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3586, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3587(self):
        config = {'hosts': 5, 'slots': 1, 'replicas': 1, 'demand': 79, 'throughput': 7, 'ticks': 4, 'failure': 1, 'recovery': 0, 'seed': 3587, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3588(self):
        config = {'hosts': 1, 'slots': 3, 'replicas': 3, 'demand': 133, 'throughput': 40, 'ticks': 8, 'failure': 0.5, 'recovery': 0.3, 'seed': 3588, 'policy': 'pack', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3589(self):
        config = {'hosts': 2, 'slots': 5, 'replicas': 2, 'demand': 150, 'throughput': 35, 'ticks': 6, 'failure': 0.1, 'recovery': 1, 'seed': 3589, 'policy': 'spread', 'workload': 'ramp', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3590(self):
        config = {'hosts': 6, 'slots': 8, 'replicas': 10, 'demand': 122, 'throughput': 19, 'ticks': 9, 'failure': 0.5, 'recovery': 1, 'seed': 3590, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3591(self):
        config = {'hosts': 4, 'slots': 5, 'replicas': 14, 'demand': 90, 'throughput': 27, 'ticks': 4, 'failure': 0.1, 'recovery': 1, 'seed': 3591, 'policy': 'spread', 'workload': 'ramp', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3592(self):
        config = {'hosts': 4, 'slots': 7, 'replicas': 21, 'demand': 63, 'throughput': 30, 'ticks': 12, 'failure': 1, 'recovery': 0, 'seed': 3592, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3593(self):
        config = {'hosts': 7, 'slots': 7, 'replicas': 4, 'demand': 50, 'throughput': 12, 'ticks': 8, 'failure': 1, 'recovery': 0.3, 'seed': 3593, 'policy': 'spread', 'workload': 'random', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3594(self):
        config = {'hosts': 7, 'slots': 4, 'replicas': 23, 'demand': 123, 'throughput': 5, 'ticks': 7, 'failure': 1, 'recovery': 1, 'seed': 3594, 'policy': 'spread', 'workload': 'burst', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3595(self):
        config = {'hosts': 7, 'slots': 5, 'replicas': 12, 'demand': 100, 'throughput': 22, 'ticks': 6, 'failure': 0.1, 'recovery': 0, 'seed': 3595, 'policy': 'pack', 'workload': 'steady', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3596(self):
        config = {'hosts': 4, 'slots': 6, 'replicas': 19, 'demand': 83, 'throughput': 32, 'ticks': 10, 'failure': 0.5, 'recovery': 0.3, 'seed': 3596, 'policy': 'pack', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3597(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 8, 'demand': 104, 'throughput': 1, 'ticks': 9, 'failure': 1, 'recovery': 0.3, 'seed': 3597, 'policy': 'spread', 'workload': 'steady', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3598(self):
        config = {'hosts': 3, 'slots': 3, 'replicas': 8, 'demand': 66, 'throughput': 15, 'ticks': 6, 'failure': 0, 'recovery': 1, 'seed': 3598, 'policy': 'spread', 'workload': 'random', 'autoscale': False}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

    def test_case_3599(self):
        config = {'hosts': 7, 'slots': 2, 'replicas': 14, 'demand': 40, 'throughput': 16, 'ticks': 3, 'failure': 1, 'recovery': 1, 'seed': 3599, 'policy': 'spread', 'workload': 'burst', 'autoscale': True}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["served"] + result["dropped"], result["demand"])
        self.assertEqual(result["served"], sum(row["served"] for row in result["timeline"]))
        self.assertEqual(result["demand"], sum(row["demand"] for row in result["timeline"]))
        for row in result["timeline"]:
            self.assertEqual(row["running"], sum(row["allocation"]))
            self.assertEqual(row["running"] + row["pending"], row["desired"])
            self.assertLessEqual(row["served"], row["running"] * config["throughput"])
            self.assertEqual(row["served"] + row["dropped"], row["demand"])
            for up, count in zip(row["healthy"], row["allocation"]):
                self.assertTrue(0 <= count <= (config["slots"] if up else 0))

