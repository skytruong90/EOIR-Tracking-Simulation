import unittest
from eoir import AB,simulate,metrics
class Tests(unittest.TestCase):
    def test_filter_initializes(self): self.assertEqual(AB().step(10,.1),10)
    def test_repeatable(self): self.assertEqual(simulate(10,1),simulate(10,1))
    def test_availability_range(self): self.assertTrue(0<=metrics(simulate(20))["availability"]<=1)
if __name__=="__main__": unittest.main()
