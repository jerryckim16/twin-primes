# Check G(c) = 1/c - T(c) against the literal formula (6.3) with a larger eps=0.03
import sys; sys.path.insert(0,'.')
import numpy as np
import indep_G as G
from sievefun import F, f
from scipy.integrate import quad, dblquad
from engine import NestedActive
e=0.03; th=(3-e)/5; c=G.rhop
F1=lambda s: F(np.array([s]))[0]; f1=lambda s: f(np.array([s]))[0]
a=F1(th/e)/e
b=-quad(lambda t: f1((th-t)/e)/t, e, c, epsabs=1e-13, epsrel=1e-13)[0]/e
cc=dblquad(lambda u,t: F1((th-t-u)/e)/(t*u), e, c, lambda t: e, lambda t: t, epsabs=1e-12, epsrel=1e-12)[0]/e
def tri(m=10):
    pl,ac=G.triple_planes()
    full=lambda P: f(((G.theta3(P)-P[:,0]-P[:,1]-P[:,2])/P[:,2]))/(P[:,0]*P[:,1]*P[:,2]**2)
    N=NestedActive(3,[G.K(e),G.K(e),G.K(e)],[G.K(c),G.X(0),G.X(1)],pl,ac,full,m=m)
    return N.integrate()
d=-tri()
pl,ac=G.triple_planes()
T=NestedActive(3,[G.K(e),G.K(e),G.K(e)],[G.K(c),G.X(0),G.X(1)],pl,ac,G.integrand_T,m=10).integrate()
print("literal (6.3):", a+b+cc+d, "  1/c - T:", 1/c - T, " (1/eps-term args min:", (th-2*c)/e, ")")
