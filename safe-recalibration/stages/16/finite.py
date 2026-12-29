"""Enumerated-input minimax program. No prior is passed to the policy."""
from itertools import product
import csv
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import numpy as np
def game(T,h,m,kinds):
    histories={}
    paths=[]
    for bits in product([0,1],repeat=T):
        for k in kinds:
            r=[min(T,[i+1,3*(i//3+1),i+1+bits[(i+1)%T]*3][k]) for i in range(T)]
            advice=[];nodes=[];expert=[0.,0.,0.]
            for t in range(T):
                seen=tuple((i,r[i],bits[i]) for i in range(t) if r[i]<=t)
                def available(j):
                    c=0
                    for i,x in enumerate(advice):
                        c=min(h,c+1-x[j]*(r[i]>t or not bits[i]))
                        assert c>=-1e-9
                    return min(m,c+1)
                x=(0,available(1),available(2) if t>=2 else 0)
                advice.append(x)
                expert=[a+(2*bits[t]-1)*b for a,b in zip(expert,x)]
                nodes.append(histories.setdefault((tuple(advice),seen),len(histories)))
            paths.append((nodes,bits,r,max(expert)))
    N=len(histories)
    ii=[];jj=[];aa=[];b=[]
    for nodes,bits,r,star in paths:
        for t in range(T):
            for i in range(t+1):
                if r[i]>t or bits[i]==0:
                    ii.append(len(b));jj.append(nodes[i]);aa.append(1)
            b.append(t+1)
        for i in range(T):
            ii.append(len(b));jj.append(nodes[i]);aa.append(1-2*bits[i])
        ii.append(len(b));jj.append(N);aa.append(-1);b.append(-star)
    A=coo_matrix((aa,(ii,jj)),shape=(len(b),N+1)).tocsr()
    res=linprog(np.r_[np.zeros(N),1.],A_ub=A,b_ub=b,bounds=[(0,m)]*N+[(None,None)],method='highs')
    assert res.success
    def worst(a):
        out=-1e9
        for nodes,bits,r,star in paths:
            cash=0.;g=0.
            for i,node in enumerate(nodes):
                cash-=sum(a[nodes[j]]*bits[j] for j in range(i) if r[j]==i)
                cash+=a[node]
                g+=bits[i]*m-abs(bits[i]*m-a[node])
                assert cash<=i+1+1e-7
            out=max(out,star-g)
        return out
    value=worst(res.x)
    dual=np.dot(b,res.ineqlin.marginals)+m*sum(res.upper.marginals[:-1])
    assert max(abs(value-res.fun),abs(value-dual))<1e-7
    return N,round(value,8)
rows=[]
for h,m in product((0,.5,2,6),(2,2.5,3)):
    sol=[game(6,h,m,k) for k in [[0],[1],[2],[0,1,2]]]
    values=[s[1] for s in sol]
    assert max(values[:3])<=values[-1]+1e-7
    rows.append((h,m,sol[-1][0],*values))
with open('results/finite.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['h','m','nodes','immediate','triples','dependent','union']);w.writerows(rows)
print('Finite LPs with path replay and primal-dual objective checks:',4*len(rows))
