import unittest
from embodied_memory import Memory, trial
class TestAlgorithm(unittest.TestCase):
    def test_recency(self):
        m=Memory(1);m.observe("mug","a",0);m.observe("mug","b",10)
        self.assertEqual(m.rank("mug",["a","b"],10),["b","a"])
    def test_unseen(self):
        self.assertEqual(Memory().rank("x",["b","a"],0),["b","a"])
    def test_determinism(self):
        self.assertEqual(trial(9),trial(9))
