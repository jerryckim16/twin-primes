"""S109: independent second program for two F8 float numbers (written without reading the existing scripts).

A (outline claims #9/#10): cost of Lichtman 2021 G5 2-d repair,
   R(tau2) = (2/5) int_{1/5}^{tau2} int_{max(rho',lo(t))}^{t} [1/(L-t-u) - 1/(theta(t)-t-u)] du dt/(t u),
   theta(t)=(2-t)/3, lo(t)=(1-2t)/3 ("full") or (1-t)/4 ("K").  (1/rho')F(s/rho') with F=2e^g/s, divided by 5e^g.
   Inner u-integral in closed form (partial fractions), outer t by mpmath quad; cross-checked by 2-D mpmath quad.
B (claim #16): fallback cost on K={u<=t, t+4u>1} at Pascadi theta=0 printed params (Lichtman 2023 (7.12)):
   level th(t)=min((1+t)/2,(2-3t)/2), th(t,u,v) per Pascadi (vartheta-123) with delta->0; f-terms TC (G(mu)),
   T5 (G5 3-d) lowered to level L; M5 (G5 2-d, (1/rho')F((th(t)-t-u)/rho')) lowered to L.
   dC = (SI*dTC + dT5 + dM5)/(5e^g).  F,f: own Chebyshev-piecewise solution of the delay-differential system.
Float only.  Usage: python3 code/explore/indep_f8_costs_s109.py
"""
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.integrate import quad
EG=np.exp(np.euler_gamma)
# --- linear sieve F,f via Chebyshev pieces on unit intervals ---
SMAX=60; DEG=40
Fp={}; fp={}
def mk(fun,a): # chebyshev on [a,a+1]
    x=np.cos(np.pi*(np.arange(DEG+1)+0.5)/(DEG+1)); s=a+0.5+0.5*x
    return C.chebfit(x,fun(s),DEG)
def ev(p,a,s): return C.chebval(2*(s-a)-1,p)
def antider(p,a,s): # int_a^s of piece
    P=C.chebint(p,lbnd=-1)*0.5; return C.chebval(2*(s-a)-1,P)
for a in (1,2): Fp[a]=mk(lambda s:2*EG/s,a)
fp[2]=mk(lambda s:2*EG*np.log(s-1)/s,2); fp[3]=mk(lambda s:2*EG*np.log(s-1)/s,3)
for a in range(3,SMAX):
    # F on [a,a+1]: sF(s)=aF(a)+int_a^s f(x-1)dx ; f(x-1) on piece a-1
    if a>=3:
        Fa=ev(Fp[a-1],a-1,a) if a>3 else 2*EG/3
        if a==3: Fp[3]=mk(lambda s:(3*(2*EG/3)+antider(fp[2],2,s-1))/s,3)
        else: Fp[a]=mk(lambda s,a=a,Fa=Fa:(a*Fa+antider(fp[a-1],a-1,s-1))/s,a)
    b=a+1
    if b>=4 and b<SMAX:
        fb=ev(fp[b-1],b-1,b)
        fp[b]=mk(lambda s,b=b,fb=fb:(b*fb+antider(Fp[b-1],b-1,s-1))/s,b)
def F(s):
    if s<=3: return 2*EG/s
    if s>=SMAX: return 1.0
    a=int(np.floor(s)); return ev(Fp[a],a,s)
def f(s):
    if s<=2: return 0.0
    if s>=SMAX: return 1.0
    a=int(np.floor(s)); return ev(fp[a],a,s)
# checks: known F(4)? f(4)=2e^g log3/4; F,f ->1
print('f(4)',f(4),2*EG*np.log(3)/4,'F(5)',F(5),'f(6)',f(6),'F(10)',F(10),'f(10)',f(10),'1-f(30)',1-f(30))
# --- Pascadi theta=0 levels (delta->0) ---
def th1(x): return min((1+x)/2,(2-3*x)/2)
def psi(x,y): return x if x>=y else 0.0
def w(t1,t2,t3): return psi(min((5-3*t3)/8,1-2*t2),(1+t1)/2)
def th3(t,u,v):
    return max(th1(t),th1(u),th1(t+u),th1(t+u+v),w(t,u,v),w(u,t,v),
               psi(th1(t+v),t+2*u+v),psi(th1(u+v),2*t+u+v))
rho,tau3,mu,rhop,tau2,eps,tau1=0.275,0.24589,0.210,0.12313,0.211,0.002,0.163
SI_json=0.18085559710770294; SI_L=0.1806745102
def d3(L,tlo,thi,ulo_fn,vhi_fn):
    def inner_v(t,u):
        vh=vhi_fn(t,u)
        # f(s_old)>0 only if v<(th-t-u)/3 <= (5/8-t-u)/3
        vh=min(vh,(0.625-t-u)/3)
        if vh<=eps: return 0.0
        g=lambda v:(f((th3(t,u,v)-t-u-v)/v)-f((L-t-u-v)/v))/v**2
        # breakpoints: grid where th3 jumps
        vs=np.linspace(eps,vh,401); pts=[]
        th=[th3(t,u,v) for v in vs]
        for i in range(400):
            if abs(th[i+1]-th[i])>1e-3*(vs[1]-vs[0])*10:
                lo,hi=vs[i],vs[i+1]
                for _ in range(50):
                    m=(lo+hi)/2
                    if abs(th3(t,u,m)-th[i])<1e-14+abs(th[i+1]-th[i])/2*0 and th3(t,u,m)==th[i]: lo=m
                    else: hi=m
                pts.append(hi)
        pts+=[(L-t-u)/3] if eps<(L-t-u)/3<vh else []
        pts=sorted(set(p for p in pts if eps<p<vh))
        return quad(g,eps,vh,points=pts or None,limit=400,epsabs=1e-14,epsrel=1e-11)[0]
    def inner_u(t):
        lo=ulo_fn(t)
        if lo>=t: return 0.0
        return quad(lambda u:inner_v(t,u)/u,lo,t,limit=200,epsabs=1e-13,epsrel=1e-10)[0]/t
    return quad(inner_u,tlo,thi,limit=200,epsabs=1e-12,epsrel=1e-9)[0]
def costs(L):
    K=lambda t:(1-t)/4
    dTC=d3(L,max(tau1,0.2),mu,lambda t:max(eps,K(t)),lambda t,u:u)
    dT5=d3(L,max(rhop,0.2),mu,lambda t:max(rhop,K(t)),lambda t,u:rhop)
    # M5: (1/rho') int F(s) with s<=3 -> 2e^g/(lev-t-u)
    def mi(t):
        lo=max(rhop,K(t)); 
        if lo>=t: return 0.0
        a=L-t; b=th1(t)-t
        for c in (a,b): assert c-t>0
        Fn=lambda u:F((L-t-u)/rhop); Fo=lambda u:F((th1(t)-t-u)/rhop)
        return quad(lambda u:(Fn(u)-Fo(u))/u,lo,t,epsabs=1e-14,epsrel=1e-12)[0]/(rhop*t)
    dM5=quad(mi,mu,tau2,epsabs=1e-14,epsrel=1e-12)[0]
    dG5=dT5+dM5
    out={}
    for nm,SI in (('SI_json',SI_json),('SI_Lichtman_table',SI_L)):
        out[nm]=(SI*dTC+dG5)/(5*EG)
    return dict(dTC=dTC,dT5=dT5,dM5=dM5,dG5=dG5,**out)
def _mainB():
    pass
import mpmath as mp
mp.mp.dps=30
def R(tau2,L,mode='full',rho=mp.mpf('0.12')):
    def inner(t):
        th=(2-t)/3; a=L-t; b=th-t
        lo=max(rho,(1-2*t)/3 if mode=='full' else (1-t)/4); hi=t
        if hi<=lo: return mp.mpf(0)
        G=lambda c,u: (mp.log(u)-mp.log(c-u))/c   # int du/(u(c-u))
        return (G(a,hi)-G(a,lo))-(G(b,hi)-G(b,lo))
    return mp.mpf(2)/5*mp.quad(lambda t: inner(t)/t,[mp.mpf(1)/5,tau2])
def Rbrute(tau2,L,mode='full',rho=0.12):
    f=lambda t: mp.quad(lambda u:(1/(L-t-u)-1/((2-t)/3-t-u))/u,[max(rho,(1-2*t)/3 if mode=='full' else (1-t)/4),t])/t
    return mp.mpf(2)/5*mp.quad(f,[mp.mpf(1)/5,tau2])
if __name__=='__main__':
    print('== A ==  rho-prime independence: lower limit (1-2t)/3 >= 0.194 > 0.12 for t<=0.20867')
    cases=[('full',mp.mpf('0.20867'),mp.mpf(11)/21,2.0117e-3),('K',mp.mpf('0.20867'),mp.mpf(1)/2,2.5359e-3),
           ('full',mp.mpf('0.2032'),mp.mpf(11)/21,2.664907629e-4),('full',mp.mpf('0.2032'),mp.mpf(11)/21-mp.mpf('1e-9'),2.664907629e-4),
           ('K',mp.mpf('0.20867'),mp.mpf(11)/21,1.5247e-3),('full',mp.mpf('0.20867'),mp.mpf(1)/2,3.34e-3)]
    for mode,t2,L,cl in cases:
        v=R(t2,L,mode); vb=Rbrute(t2,L,mode); v0=R(t2,L,mode,rho=mp.mpf('0.10'))
        print(f'{mode:4s} tau2={mp.nstr(t2,6)} L={mp.nstr(L,12)}  R={mp.nstr(v,13)}  2Dquad={mp.nstr(vb,13)}  rho=0.10:{mp.nstr(v0,13)}  claim={cl}  rel={mp.nstr(v/cl-1,3)}')
    print('== B ==')
    for L,cl in ((11/21,0.0030028),(0.5,4.93e-3)):
        r=costs(L); print('L=',L,r,' claim',cl,' rel(SI_json)',r['SI_json']/cl-1)
