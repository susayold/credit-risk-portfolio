"""Enumerate raw observable histories, including the unknown switch into fillers.
Audit of the proof snippets without loading the trained policies or stored LP rows.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import comb
import json

def history(N,L,c):
    T=N*L
    gain=defaultdict(F);prob=F(0);imb=F(0);val=F(0);paths=0
    for n in range(1,N+1):
        tail=T-n*L
        for seq in product((-1,1),repeat=n):
            if any(sum(seq[:j])**2>=j*c*c for j in range(1,n)):continue
            if n<N and sum(seq)**2<n*c*c:continue
            informed=sum(comb(n,j)*comb(tail,k)*abs(L*(2*j-n)+2*k-tail)
                         for j in range(n+1) for k in range(tail+1))
            val+=F(informed,2**(2*n+tail))
            for rest in product((-1,1),repeat=tail):
                path=tuple(v for v in seq for _ in range(L))+rest
                p=F(1,2**(n+tail));prob+=p;paths+=1
                imb+=p*abs(sum(path))
                public=[]
                for t in range(T):
                    if t and t<=n*L and t%L==0:
                        public.extend((t,i,path[i]) for i in range(t-L,t))
                    elif t>n*L:public.append((t,t-1,path[t-1]))
                    gain[(t,tuple(public))]+=p*path[t]
    assert prob==1 and not any(gain.values())
    return dict(N=N,L=L,paths=paths,histories=len(gain),ratio=str(imb/val))

def tangent():
    grid=[F(i,6) for i in range(7)]
    count=0
    for K,alpha,x,z,u in product([2,9,99],[F(1,100),F(1,2),F(1),F(7,5)],grid,grid,grid):
        a=alpha*(u+F(1,K))
        f=lambda y:(y-u)**2/(a+abs(y-u))
        grad=(x-u)*(abs(x-u)+2*a)/(a+abs(x-u))**2
        rem=f(z)-f(x)-grad*(z-x)
        assert 0<=rem<=4*(x-z)**2/((x+z+F(2,K))*min(1,alpha))
        if (x-u)*(z-u)>=0:
            assert rem==a*a*(x-z)**2/((a+abs(x-u))**2*(a+abs(z-u)))
        count+=1
    return count

if __name__=='__main__':
    result=dict(tangent=tangent(),histories=[history(N,L,F(11,10)) for N,L in
                 [(4,1),(4,2),(4,3),(4,5),(4,6),(5,3),(6,2)]])
    print(result)
    Path('results/independent.json').write_text(json.dumps(result,indent=2)+'\n')
