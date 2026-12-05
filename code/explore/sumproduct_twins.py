"""Exploration (5 Dec 2026, Session 82): sum-product statistics of the twin-prime set.
Is the set T of lesser twin primes <= X more (or less) additively/multiplicatively structured than
random subsets of the primes of the same size (matched mod 6 and in size profile)?
Statistics: |T+T|/|T|^2, |T*T|/|T|^2 (counting distinct sums/products), and normalized additive energy.
Comparison: R = random subsets of primes p ≡ 5 mod 6 (all lesser twins >3 are ≡ 5 mod 6), same cardinality,
sampled with the same density profile (weight ~ 1/log p, i.e. twins thin like 1/log^2 vs primes 1/log).
Usage: /usr/bin/python3 -I sumproduct_twins.py X trials [z ...]
For each z, a further null samples from {p in P5 : p+2 has no prime factor <= z} (local structure matched)."""
import sys, random, numpy as np
X=int(sys.argv[1]); trials=int(sys.argv[2]); random.seed(1)
s=np.ones(X+3,bool); s[:2]=False
for i in range(2,int((X+2)**.5)+1):
    if s[i]: s[i*i::i]=False
P=np.nonzero(s[:X+1])[0]
T=[int(p) for p in P if p>3 and s[p+2]]
P5=[int(p) for p in P if p%6==5]
def stats(A):
    A=np.array(sorted(A),dtype=np.int64); n=len(A)
    S=(A[:,None]+A[None,:])[np.triu_indices(n)]
    M=(A[:,None]*A[None,:])[np.triu_indices(n)]
    us,c=np.unique(S,return_counts=True)
    # additive energy over ordered pairs: r(s)=2c for s=a+b,a!=b ; 1 for a=a
    diag=np.zeros_like(c); 
    d=np.isin(us,2*A); diag[d]=1
    r=2*c-diag
    E=float((r.astype(float)**2).sum())
    return len(us)/n**2, len(np.unique(M))/n**2, E/n**3
print(f"X={X} |T|={len(T)} |P5|={len(P5)}")
st=stats(T); print("twins   sum %.5f prod %.5f E/n^3 %.4f"%st)
w=np.array([1/np.log(p) for p in P5]); w/=w.sum()
res=[]
for t in range(trials):
    R=np.random.default_rng(t).choice(P5,size=len(T),replace=False,p=w)
    res.append(stats(R))
res=np.array(res); m=res.mean(0); sd=res.std(0,ddof=1)
print("random  sum %.5f prod %.5f E/n^3 %.4f"%tuple(m))
print("sd      sum %.5f prod %.5f E/n^3 %.4f"%tuple(sd))
print("z       sum %.2f prod %.2f E %.2f"%tuple((np.array(st)-m)/sd))
for z in [int(a) for a in sys.argv[3:]]:
    Q=[p for p in P5 if all((p+2)%q for q in range(5,z+1) if s[q])]
    wq=np.array([1/np.log(p) for p in Q]); wq/=wq.sum()
    rz=np.array([stats(np.random.default_rng(1000+t).choice(Q,size=len(T),replace=False,p=wq)) for t in range(trials)])
    mz=rz.mean(0); sz=rz.std(0,ddof=1)
    print("z-rough null z=%d |pool|=%d mean E/n^3 %.4f sd %.4f  zscore E %.2f  sum %.2f prod %.2f"%(z,len(Q),mz[2],sz[2],(st[2]-mz[2])/sz[2],(st[0]-mz[0])/sz[0],(st[1]-mz[1])/(sz[1] or 1)))
# control: a structured subset (every other twin -> similar), and an AP-like subset of P5 with arithmetic bias mod 30
C=[p for p in P5 if p%5==1][:len(T)]
print("control(P5 ∩ 1 mod 5, first |T|) sum %.5f prod %.5f E/n^3 %.4f"%stats(C))
