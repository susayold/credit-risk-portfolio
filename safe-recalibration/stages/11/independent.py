"""Expand every certificate into the original two-bit loss game.
No LP, numpy or import from prices. Integer comparisons after clearing denominators.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import lcm,factorial
import gzip,json,csv,itertools
def read(n):
    return json.loads(gzip.open('results/price%d.json.gz'%n).read())
def check(n,policy,ds,p):
    r=F(policy['price'])
    x=list(map(F,policy['x']))
    weights={int(i):F(w) for i,w in policy['dual'].items()}
    assert all(w>=0 for w in weights.values()) and all(abs(f)<=1 for f in x)
    U=lcm(*(a.denominator for a in weights.values()))
    X=lcm(*(a.denominator for a in x))
    # action in [0,1], denominator 2X
    actions=[X+int(z*X) for z in x]
    counters=defaultdict(int);index={};bound=0;cost=0
    for j,d in enumerate(ds):
        times=tuple(i+dd for i,dd in enumerate(d))
        cap=2*X*p[j]*r
        rhs=cap.numerator//cap.denominator
        for bits in itertools.product((0,1),repeat=n-1):
            # Certificate order fixes first bit to 1, tails in lexicographic order.
            serial=j*2**(n-1)+sum(b*2**(n-2-i) for i,b in enumerate(bits))
            u=int(U*weights.pop(serial,0))
            for flip in (0,1):
                path=tuple(b^flip for b in (1,)+bits)
                history=[None]*n
                loss=0
                for t,y in enumerate(path):
                    for i in range(t):
                        if times[i]==t:history[i]=(t,path[i])
                    h=tuple(history[:t])
                    first=next((e for e in h if e is not None),None)
                    if first is None:a=X
                    else:
                        different=1-first[1]
                        canonical=tuple((e[0],e[1]^different) if e else None for e in h)
                        pos=index.setdefault(canonical,len(index))
                        a=actions[pos]
                        if different:a=2*X-a
                    loss+=2*X-a if y else a
                    if u:counters[h]+=u*(1-2*y)
                oracle=min(sum(path),n-sum(path))
                assert loss-2*X*oracle<=rhs
                if u:
                    cost+=u*(sum(path)-oracle)
                    bound+=u*p[j]
    assert not weights and len(index)==len(x)
    assert bound==U and cost+sum(min(0,v) for v in counters.values())==U*r
    return r
def main():
    out=[]
    for n in range(1,8):
        doc=read(n)
        ds=list(itertools.product(*(range(1,t+1) for t in range(n,0,-1))))
        assert len(ds)==len(doc['known'])==factorial(n)
        pp=[check(n,sol,[d],[F(1)]) for d,sol in zip(ds,doc['known'])]
        price=check(n,doc['hidden'],ds,pp)
        out.append([n,len(ds),len(ds)*2**n,str(price),len(doc['hidden']['dual'])])
        print(out[-1],flush=True)
    with open('results/prices.csv','w') as fp:
        w=csv.writer(fp);w.writerow(['T','schedules','full_paths','price','support']);w.writerows(out)
if __name__=='__main__':main()
