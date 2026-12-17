import unittest
from embodied_memory.external_eval import evaluate
class TestExternal(unittest.TestCase):
    def test_no_future_observation(self):
        e={"scene":"s","object_type":"Mug","shortest_path":[{"x":0,"z":0}]}
        r=evaluate([e,e,e])
        self.assertEqual(r["scored_after_first_observation"],2)
        self.assertEqual(r["frequency_hits"],2)
