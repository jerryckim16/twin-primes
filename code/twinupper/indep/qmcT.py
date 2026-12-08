import sys; sys.path.insert(0,'.')
import numpy as np
from indep_G import integrand_T, eps, rhop, t1
from scipy.stats import qmc
vmin=0.003
def T(c, logn=22, reps=8):
    vals=[]
    for r in range(reps):
        S=qmc.Sobol(3, scramble=True, seed=r).random_base2(logn)
        # map: t in (eps,c); u=t*... use u = eps+(t-eps)*s2, v = exp(log vmin + (log u - log vmin) s3)
        t=eps+(c-eps)*S[:,0]; u=eps+(t-eps)*S[:,1]
        ok=u>vmin
        lu=np.log(np.maximum(u,vmin)); lv=np.log(vmin)+(lu-np.log(vmin))*S[:,2]; v=np.exp(lv)
        jac=(c-eps)*(t-eps)*(lu-np.log(vmin))*v
        P=np.c_[t,u,v]
        g=np.where(ok, integrand_T(P)*jac, 0)
        vals.append(g.mean())
    return np.mean(vals), np.std(vals)/np.sqrt(reps)
for c in (rhop,t1):
    print(c, T(c), flush=True)
