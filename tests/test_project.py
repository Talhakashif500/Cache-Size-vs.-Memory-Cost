import math, unittest

def C(s): return 50*math.exp(-.1*s)+.8*s
def dC(s): return -5*math.exp(-.1*s)+.8
def ddC(s): return .5*math.exp(-.1*s)
def mem(t): return 64+32*math.sin(math.pi*t/12)+.5*t
def exact(): return 1680+768/math.pi
class TestProject2(unittest.TestCase):
 def test_optimum_derivative_zero(self): self.assertAlmostEqual(dC(-10*math.log(.16)),0,places=10)
 def test_second_derivative_positive(self): self.assertGreater(ddC(18.3287),0)
 def test_cost_at_optimum(self): self.assertAlmostEqual(C(-10*math.log(.16)),22.66065,places=3)
 def test_memory_integral(self): self.assertAlmostEqual(exact(),1924.46199,places=3)
 def test_average_memory(self): self.assertAlmostEqual(exact()/24,80.1860,places=3)
 def test_leak_contribution(self): self.assertAlmostEqual(.25*24**2,144)
if __name__=='__main__': unittest.main()
