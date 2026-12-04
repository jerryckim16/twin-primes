import sys, random
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from linear_complexity_lambda import berlekamp_massey_profile as bm, liouville_upto
N=4000
def dev(b):
    p=bm(b); return max(abs(p[k]-(k+1)/2) for k in range(len(p)))
rnd=random.Random(1)
# random bits on odd n, forced b_{2n}=b_n+1
for c in (1,0):
  for t in range(3):
    b=[0]*(N+1)
    for n in range(1,N+1):
        b[n]= (b[n//2]+c)%2 if n%2==0 else rnd.getrandbits(1)
    print("forced b2n=bn+%d"%c, "dev",dev(b[1:]), "dev(start n=0 with s0=1)", dev([1]+b[1:]))
# random completely multiplicative
lam,isp=liouville_upto(N+10)
for t in range(3):
    sgn={}
    b=[0]*(N+1)
    for n in range(2,N+1):
        m=n; s=0; p=2
        while m>1:
            while m%p==0:
                if p not in sgn: sgn[p]=rnd.getrandbits(1) if p!=2 else 1
                s^=sgn[p]; m//=p
            p+=1
        b[n]=s
    print("random compl. mult., f(2)=-1: dev",dev(b[1:]))
b=[(1-lam[n])//2 for n in range(N+1)]
print("lambda from n=1:",dev(b[1:]),"from n=2:",dev(b[2:]), "n=3",dev(b[3:]))
print("WM check s_{2i+1}=s_{2i}+s_i with s_i=b_i:", all(b[2*i+1]==(b[2*i]+b[i])%2 for i in range(1,N//2)))
