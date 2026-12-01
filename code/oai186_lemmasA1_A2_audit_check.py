# Audit (fresh context, 1 Dec 2026) of notes/oai186-lemmasA1-A2-check.md: independent code (not shared with
# code/oai186_lemmasA1_A2_check.py). Step 1 of the LWW divisor card on structured n up to ~1e40 (exact divisor
# enumeration from known factorisations), and Prop E middle form on intervals at heights 1e6..1e12. /usr/bin/python3 -I.
import random, itertools
from math import gcd, prod
rng = random.Random(777)

def primes_upto(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
P = primes_upto(200000)

def factor(n):
    f={}
    for p in P:
        if p*p>n: break
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
    if n>1: f[n]=f.get(n,0)+1
    return f

def tau_f(f): return prod(e+1 for e in f.values())

def best_small_div_tau(f, n, k):
    # max tau(d) over d | n with d^k <= n, via enumeration of exponent vectors
    ps=list(f.items()); best=1
    def rec(i,d,t):
        nonlocal best
        if i==len(ps):
            if t>best: best=t
            return
        p,e=ps[i]; dd=d
        for j in range(e+1):
            if dd**k>n: break
            rec(i+1,dd,t*(j+1)); dd*=p
    rec(0,1,1); return best

# Step 1: tau(n) <= 2^(2k-1) * max_{d|n, d^k<=n} tau(d)^(2k)
fails=0; worst={}; cases=0
fams=[]   # factorisation dicts
for r in range(1,13): fams.append({p:1 for p in P[:r]})            # primorials
for _ in range(400):                        # random smooth / mixed n up to ~1e40
    ex = {p: rng.randint(1,5) for p in rng.sample(P[:20], rng.randint(0,5))}
    for p in rng.sample(P[1000:], rng.randint(0,7)): ex[p]=ex.get(p,0)+1
    if ex: fams.append(ex)
fams += [{2:j} for j in range(1,80)] + [{3:j,5:1} for j in range(1,40)] + [factor(n) for n in range(2,3000)]
fams += [{P[2000+i]:1 for i in range(r)} for r in range(1,10)]   # few, large prime factors
fams += [{2:1, **{P[2000+i]:1 for i in range(r)}} for r in range(1,10)]
fams += [{}]   # n = 1
def val(f): return prod(p**e for p,e in f.items())
for k in (1,2,3,4,5):
    for f in fams:
        n=val(f); t=tau_f(f); b=best_small_div_tau(f,n,k)
        cases+=1
        r=t/(2**(2*k-1)*b**(2*k))
        worst[k]=max(worst.get(k,0),r)
        if t>2**(2*k-1)*b**(2*k): fails+=1; print("FAIL step1",n,k)
print("Step1: cases",cases,"fails",fails,"max ratio by k",{k:round(v,4) for k,v in worst.items()})
# negative control: exponent 2k-1 in place of 2k with constant 1 (should fail somewhere)
neg=sum(1 for k in (2,3) for f in fams if tau_f(f)>best_small_div_tau(f,val(f),k)**(2*k-1))
print("Step1 control (tau <= max tau(d)^(2k-1), const 1): failures",neg)

# Prop E middle form, intervals at heights up to 1e12, tau via segmented factorisation
def tau_range(lo,hi):
    rem=list(range(lo,hi+1)); t=[1]*(hi-lo+1)
    for p in P:
        if p*p>hi: break
        st=(-lo)%p
        for i in range(st,hi-lo+1,p):
            e=0
            while rem[i]%p==0: rem[i]//=p; e+=1
            t[i]*=e+1
    for i in range(hi-lo+1):
        if rem[i]>1: t[i]*=2
    return t
def taus_upto(n):
    t=[0]+[1]*n
    for d in range(2,n+1):
        for j in range(d,n+1,d): t[j]+=1
    return t
T=taus_upto(10**5)
bad=0; tr=0; mx=0
for _ in range(120):
    m=rng.choice((1,2,3)); k=rng.choice((2,3,4))
    X0=rng.choice((10**6,10**8,10**10,10**12)); K=rng.choice((100,1000,5000))
    lo=rng.randint(max(1,X0//2),X0); hi=lo+K-1
    q=rng.choice((1,2,6,30,rng.randint(1,500),rng.randint(1,5000)))
    a=rng.randrange(q) if q>1 else 0
    while gcd(a,q)!=1: a=rng.randrange(q)
    tv=tau_range(lo,hi)
    S=sum(tv[n-lo]**m for n in range(lo,hi+1) if (n-a)%q==0)
    # d^k <= hi
    D=int(round(hi**(1/k)))+2
    while D**k>hi: D-=1
    if D>10**5: continue
    B=2**(m*(2*k-1))*sum(T[d]**(2*k*m)*(K//(d*q)+1) for d in range(1,D+1) if gcd(d,q)==1)
    tr+=1; mx=max(mx,S/B)
    if S>B: bad+=1; print("FAIL PropE",lo,hi,q,a,m,k)
print("PropE middle form: trials",tr,"fails",bad,"max ratio %.3g"%mx)
