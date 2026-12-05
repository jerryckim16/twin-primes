# Independent main-session check (PARI/GP via cypari2) of card O's genus identity and twin class numbers.
# Session 81 main session. Needs: pip install cypari2 sympy (python3.13). ~3 s. bnfinit class groups are GRH-conditional unless certified (bnfcertify); here a cross-check only.
import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
from sympy import factorint, isprime
bad=0; tw=[]
for n in range(4,401,2):
    N=n*n-1; f=factorint(N); d0=1
    for p,e in f.items():
        if e%2: d0*=p
    om=len([p for p in f if f[p]%2])
    bnf=pari.bnfinit(pari('x^2-%d'%d0),1)
    disc=int(pari.nfdisc(pari('x^2-%d'%d0)))
    wide=[int(c) for c in bnf.bnf_get_cyc()]; narrow=[int(c) for c in pari.bnfnarrow(bnf)[1]]
    r2w=sum(1 for c in wide if c%2==0); r2n=sum(1 for c in narrow if c%2==0)
    ok = disc==4*d0 and r2n==om and r2w==om-1 and d0%4==3
    if not ok: bad+=1; print('MISMATCH',n,d0,disc,om,wide,narrow)
    if isprime(n-1) and isprime(n+1): tw.append((n-1,int(bnf.bnf_get_no()),int(pari.bnfnarrow(bnf)[0])))
print('even n 4..400 checked, mismatches:',bad)
print('twins (p, h, h+):',tw[:15])
print('twins with h=2:',[t[0] for t in tw if t[1]==2])
