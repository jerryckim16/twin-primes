"""I_16..I_21: omega-argument analysis, readings that reproduce the printed values,
and the true m=1 (p+2 = p1p2p3p4) contribution J_n.  Run: python3 indep_I16_21.py"""
import sys; sys.path.insert(0,'.')
import numpy as np
from engine import Nested
import indep_In as M
from sievefun import f, F, omega
EG=np.exp(np.euler_gamma)
def run(n, g, m=8):
    spec=M.D4[n]; d=4
    def A(a): return M.K(d,a) if not isinstance(a,str) else M.X(d,int(a))
    lo=[A(a) for a,b in spec]; hi=[A(b) for a,b in spec]
    planes=[np.array([1.,-1,-1,-1,-1])]
    N=Nested(d,lo,hi,planes,g,m=m)
    return N.integrate()
def mk(w):
    def g(P):
        t,u,v,ww=P.T; a=(1-t-u-v-ww)/v
        return np.where(a>0, w(np.maximum(a,1e-300)), 0)/(t*u*v*v*ww)
    return g
vars_={
 'omega_true':lambda a: omega(a),
 'omega=1/a (a>0) [(f+F)/2e^g with F=2e^g/s]':lambda a:1/a,
 'omega=(f+F)/2e^g':lambda a:(f(a)+F(a))/(2*EG),
 'omega=1 on a>0':lambda a:np.ones_like(a),
 'omega=e^-g on a>0':lambda a:np.exp(-np.euler_gamma)*np.ones_like(a),
}
paper={16:0.0001314,17:0.000315,18:0.000269,19:0.000164}
for name,w in vars_.items():
    print(name, [f"{run(n,mk(w)):.7f}" for n in (16,17,18,19)])
print('paper', paper)
print('--- weight only, no support restriction (omega=1 everywhere):')
g=lambda P: 1/(P[:,0]*P[:,1]*P[:,2]**2*P[:,3])
print([f"{run(n,g):.9f}" for n in (16,17,18,19)])
for m in (6,12):
  print('omega=1 on a>0, m=',m,[f"{run(n,mk(vars_['omega=1 on a>0']),m=m):.9f}" for n in (16,17,18,19)])
rho, rhop, t1, t2, t3 = M.rho, M.rhop, M.t1, M.t2, M.t3
d=3
def A(a): return M.K(d,a) if not isinstance(a,str) else M.X(d,int(a))
def J(spec, wlo, whi, m=10):
    # wlo: number or 'v' ; integrand 1/(t u v w), w=1-t-u-v, indicator wlo<w<whi
    lo=[A(a) for a,b in spec]; hi=[A(b) for a,b in spec]
    W=np.array([1.,-1,-1,-1])
    planes=[W-np.array([whi,0,0,0])]
    planes.append(W-np.array([0,0,0,1.]) if wlo=='v' else W-np.array([wlo,0,0,0]))
    def g(P):
        t,u,v=P.T; w=1-t-u-v
        lw = v if wlo=='v' else wlo
        return np.where((w>lw)&(w<whi),1/(t*u*v*w),0.)
    return Nested(d,lo,hi,planes,g,m=m).integrate()
for m in (8,16):
  print(m,'J16',J([(t2,t3),('0',t3),('1',t3)],'v',t3,m),
   'J17',J([(t2,t3),('0',t3),('1',t3)],t3,rho,m),
   'J18',J([(t2,t3),('0',t3),(t3,rho)],'v',rho,m),
   'J19',J([(t1,t2),(t3,rho),('1',rho)],'v',rho,m))
