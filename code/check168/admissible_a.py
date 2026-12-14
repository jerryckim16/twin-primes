# Program A: admissibility of the Song-Yue 168 tuple (hexagon:2612.01611v1, Thm 3.704), by residue coverage.
H=[0,2,6,8,12,18,20,26,30,32,36,42,48,50,56,62,68,72,78,86,90,96,98,102,110,116,120,128,132,138,140,146,152,156,158,162,168]
R={2:1,3:1,5:4,7:3,11:5,13:1,17:7,19:9,23:11,29:5,31:15,37:1}  # printed missed residues
def primes(n): return [p for p in range(2,n+1) if all(p%q for q in range(2,int(p**.5)+1))]
k=len(H); assert len(set(H))==k
print("k =",k,"diameter =",max(H)-min(H))
ok=True
for p in primes(k):
    occ={h%p for h in H}; miss=sorted(set(range(p))-occ)
    print(p,"missed",miss, "printed", R.get(p), "printed-ok", R.get(p) in miss)
    ok &= bool(miss) and (R.get(p) in miss)
print("admissible (all p<=k have a free class; p>k trivially):", ok)
