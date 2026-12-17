import unittest
from embodied_memory.belief import Belief,benchmark
class TestAdvanced(unittest.TestCase):
    def test_negative_update(self):
        b=Belief(["a","b"])
        b.observe("x","a",0,False)
        self.assertEqual(b.rank("x",0),["b","a"])
    def test_transition(self):
        b=Belief(["a","b"],1)
        b.observe("x","b",0)
        self.assertEqual(b.prior("x",1),[0.5,0.5])
    def test_reproducibility(self):
        self.assertEqual(benchmark(2,10),benchmark(2,10))
