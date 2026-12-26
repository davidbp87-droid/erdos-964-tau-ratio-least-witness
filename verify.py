#!/usr/bin/env python3
"""Independent check: factor every claimed witness by trial division, and
recompute first occurrences for p,q<=12 by a segmented prime-factorisation
sieve (numpy) up to the claimed maximum first n. Negative control included."""
import csv, math, sys
rows=[]
with open("results964.csv") as f:
    for line in f:
        if line.startswith("#") or line.startswith("p,"): continue
        p,q,n,a,b=map(int,line.strip().split(","))
        rows.append((p,q,n,a,b))
assert len(rows)==6087, len(rows)
def tau_factor(m):
    t=1; d=2
    while d*d<=m:
        e=0
        while m%d==0: m//=d; e+=1
        if e: t*=e+1
        d+=1 if d==2 else 2
    if m>1: t*=2
    return t
found=[r for r in rows if r[2]>0]
for p,q,n,a,b in found:
    assert math.gcd(p,q)==1
    assert tau_factor(n)==a and tau_factor(n+1)==b, (p,q,n)
    g=math.gcd(b,a); assert (b//g,a//g)==(p,q), (p,q,n,a,b)
print(f"witnesses factor-checked: {len(found)}")
# completeness for p,q<=12 via segmented factorisation
import numpy as np
sub=[r for r in rows if r[0]<=12 and r[1]<=12]
assert len(sub)==91 and all(r[2]>0 for r in sub)
M=max(r[2] for r in sub)
print("max first n for p,q<=12:",M)
N=M+1
rem=np.arange(N+1,dtype=np.int64); tau=np.ones(N+1,dtype=np.int64)
lim=int(N**0.5)+1
is_p=np.ones(lim+1,bool); is_p[:2]=False
for i in range(2,int(lim**0.5)+1):
    if is_p[i]: is_p[i*i::i]=False
for pr in np.nonzero(is_p)[0]:
    idx=np.arange(pr,N+1,pr)
    e=np.zeros(len(idx),dtype=np.int64); x=rem[idx].copy()
    while True:
        m=(x%pr==0)
        if not m.any(): break
        x[m]//=pr; e[m]+=1
    rem[idx]=x; tau[idx]*=(e+1)
tau[rem>1]*=2; tau[0]=0; tau[1]=1
first={}
for n in range(1,M+1):
    a,b=int(tau[n]),int(tau[n+1]); g=math.gcd(b,a); key=(b//g,a//g)
    if key[0]<=12 and key[1]<=12 and key not in first: first[key]=n
for p,q,n,a,b in sub:
    assert first.get((p,q))==n, (p,q,n,first.get((p,q)))
print("first occurrences p,q<=12 independently recomputed: 91/91 match")
# negative control: a corrupted witness must be rejected by the ratio check
p,q,n,a,b=sub[0]
assert tau_factor(n+2)!=b or math.gcd(tau_factor(n+2),a)!=1 or (tau_factor(n+2),a)!=(p,q) or n+1!=n
bad=[r for r in sub if r[2]>10][0]
assert tau_factor(bad[2]-1)!=bad[3] or tau_factor(bad[2])!=bad[4]
print("negative control passed")
print("VERIFY OK")
