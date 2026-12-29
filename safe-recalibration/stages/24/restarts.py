"""Compare restart upper certificates with independent finite simplex
lower bounds and exact interval upper envelopes on small calendars."""
from itertools import product
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys,json,policy
def compositions(n,s):
    if n==1:yield (s,);return
    for a in range(s+1):
        for tail in compositions(n-1,s-a):yield (a,)+tail
B=10**9
R={'calls':0,'iterated':0,'max_iterations':0,'certified_above_by_tangent':0}
for n in range(1,7):
    for k in (1,2,4):
        # At grid measure p, f(x)=min(1,sqrt(kx)) has a global
        # supporting line at the uniform mass of each interval.
        M=6
        roots=[min(B,isqrt(k*i*B**2//M)) for i in range(M+1)]
        cells=[]
        for p in compositions(n,M):
            sums=[0]
            for v in p:sums.append(sums[-1]+v)
            cells.append([[roots[sums[j]-sums[i]] if j>=i else 0 for j in range(n+1)] for i in range(n)])
        for ends in product(*(range(i+1,n+1) for i in range(n))):
            v,it=policy.certificate(ends,k)
            L=F(max(sum(row[j] for row,j in zip(a,ends)) for a in cells),B)
            assert L<=v<=3*L
            # sqrt(kx) <= (kx/a+a)/2 at any strictly positive a.
            C=F(0);g=[F(0)]*n
            for i,r in enumerate(ends):
                if k*(r-i)>=n:C+=1;continue
                a=F(isqrt(k*(r-i)*B**2//n),B)
                C+=a/2
                for j in range(i,r):g[j]+=k/(2*a)
            assert v>=min(n,C+max(g))
            R['certified_above_by_tangent']+=int(v>=min(n,C+max(g)))
            R['calls']+=1;R['iterated']+=int(it>0)
            R['max_iterations']=max(R['max_iterations'],it)
print(R)
(Path(sys.argv[1])/'restart.json').write_text(json.dumps(R,sort_keys=True,indent=2)+'\n')
