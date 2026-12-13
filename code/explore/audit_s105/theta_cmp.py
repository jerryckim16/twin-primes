import sys, random
sys.path[:0] = ["/home/user/twin-primes/code/twinupper"]
sys.argv = ["x"]
from fractions import Fraction as Fr
import certify_R_s105 as CR
import lichtman_Gn as LG
random.seed(1); mx = 0
for _ in range(20000):
    t = random.uniform(0.002, 0.2); u = random.uniform(0.002, t); v = random.uniform(0.002, u)
    a = float(CR.theta_at(Fr(t), Fr(u), Fr(v))[0]); b = LG.theta3(t, u, v)
    mx = max(mx, abs(a - b))
print("max |theta_cert - theta3|", mx, "components", len(CR.COMP))
