import numpy as np
from scipy import integrate
eg=np.exp(np.euler_gamma)
def F(s):  # upper linear sieve fn, valid for 0<s<=3 (s<1 by monotonicity)
    assert 0<s<=3, s
    return 2*eg/s
def cost(tau2, rhop, L, lo_mode="full"):
    th=lambda t:(2-t)/3
    def lo(t):
        a=(1-2*t)/3 if lo_mode=="full" else (1-t)/4
        return max(a,rhop)
    g=lambda u,t:(F((L-t-u)/rhop)-F((th(t)-t-u)/rhop))/(rhop*t*u)
    v,e=integrate.dblquad(g,0.2,tau2,lo,lambda t:t,epsabs=1e-14,epsrel=1e-11)
    return v/(5*eg)
L=11/21
for t2 in [0.2027,0.20867]:
  for rp in [0.12563,0.12313]:
    print(t2,rp,"full L=11/21",cost(t2,rp,L),"K",cost(t2,rp,L,"K"),"full L=1/2",cost(t2,rp,0.5))
# min s
t=0.2027;print("min s new",(L-2*t)/0.12563, "old s range", ((2-t)/3-2*t)/0.12563)
# check C assembly
G={1:38.30711757554875,2:-5.205417964699195,3:-3.5113429582949465,4:-4.630101430464732,5:1.5192700616941217,6:0.7688394454244762,7:0.45634592334508345,8:0.7476347453905442}
SI=0.15645534951332238;G15=5.992327349616314;G2Wu=-5.212550389785658
s=sum(G.values());print("C622",(s+G15*SI)/(5*eg),"C624",(s-G[2]+G2Wu+G15*SI)/(5*eg))
