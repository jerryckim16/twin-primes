"""S104: cost of repairing the 2021 G5 window term (two primes in K = {t+4u>1}) at level L instead of theta(t)=(2-t)/3.
Delta C = (2/5) int_{1/5}^{tau2} int_{(1-t)/4}^{t} [1/(L-t-u) - 1/(theta(t)-t-u)] du dt/(t u).  mpmath, independent of
the helper's scipy script.  Float (mpmath quad), not a certificate."""
import mpmath as mp
mp.mp.dps = 30
tau2 = mp.mpf("0.20867")
def dC(L):
    f = lambda t: mp.quad(lambda u: (1/(L-t-u) - 1/((2-t)/3-t-u))/(t*u), [(1-t)/4, t])
    return mp.mpf(2)/5*mp.quad(f, [mp.mpf(1)/5, tau2])
for name, L in [("1/2", mp.mpf(1)/2), ("11/21", mp.mpf(11)/21), ("17/32", mp.mpf(17)/32)]:
    print(name, mp.nstr(dC(L), 8))
