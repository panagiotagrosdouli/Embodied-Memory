import unittest
from embodied_memory.spatial import trial,benchmark
class TestPhase3(unittest.TestCase):
    def test_perfect_detection(self):
        for r in trial(0,20,1).values(): self.assertEqual(r["success_rate"],1)
    def test_repeat(self):
        self.assertEqual(benchmark(2,20),benchmark(2,20))
    def test_valid_cost(self):
        for r in trial(0,20).values(): self.assertGreaterEqual(r["mean_travel_cost"],0)
