import numpy as np
from scipy import integrate
eg=np.exp(np.euler_gamma)
rho,rp,t1,t2,t3=0.27045,0.12563,0.16588,0.2027,0.24139
th=lambda t:(2-t)/3
def F(s): assert 1<=s<=3,s; return 2*eg/s
G6=integrate.dblquad(lambda u,t:F((th(t)-t-u)/rp)/(rp*t*u),t2,t3,rp,t1,epsrel=1e-11)[0]
G5b=integrate.dblquad(lambda u,t:F((th(t)-t-u)/rp)/(rp*t*u),0.2,t2,rp,lambda t:t,epsrel=1e-11)[0]
print("G6",G6,"G5 second term",G5b)
