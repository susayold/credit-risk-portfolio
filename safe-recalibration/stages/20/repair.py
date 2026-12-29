"""Exact post-verification of finite repair games and a causal extension to continuous inputs."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from math import prod
from collections import Counter
import csv,json,random
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
OUT=Path('results')
def gain(v,z):return abs(z)-abs(z-v)
def schedules(t):return product(*(range(i+1,t+1) for i in range(t)))
class Program:
    def __init__(self):
        self.bounds=[(None,None)]
        self.rows=[]
    def var(self,l,r):
        self.bounds.append((l,r));return len(self.bounds)-1
    def row(self,terms,b):
        self.rows.append((terms,b))
    def solve(self):
        R=[];C=[];V=[]
        for i,(terms,_) in enumerate(self.rows):
            for j,c in terms:R.append(i);C.append(j);V.append(c)
        A=coo_matrix((V,(R,C)),shape=(len(self.rows),len(self.bounds))).tocsr()
        s=linprog([1]+[0]*(len(self.bounds)-1),A_ub=A,b_ub=[float(b) for _,b in self.rows],bounds=self.bounds,method='highs')
        assert s.success
        exact=lambda v:Q(float(v)).limit_denominator(10**7)
        return list(map(exact,s.x)),list(map(exact,s.ineqlin.marginals))
    def verify(self,x,y):
        assert len(x)==len(self.bounds) and len(y)==len(self.rows)
        d=[Q(1)]+[Q(0)]*(len(x)-1);lb=Q(0)
        for (row,b),v in zip(self.rows,y):
            assert v<=0 and sum(a*x[j] for j,a in row)<=b
            lb+=v*b
            for j,a in row:d[j]-=v*a
        assert d[0]==0
        for j,(l,u) in enumerate(self.bounds[1:],1):
            assert l<=x[j]<=u
            lb+=min(l*d[j],u*d[j])
        assert lb==x[0],(lb,x[0])
def binary(m,ends):
    t=len(ends);p=Program();d={}
    for y in product((-1,1),repeat=t):
        past=[]
        for i in range(t):
            key=(i,tuple(y[j] for j in range(i) if ends[j]<=i))
            if key not in d:
                d[key]=p.var(0,m)
                p.row([(d[key],1)]+[(a,1) for j,a in enumerate(past) if ends[j]>i or y[j]==-1],i+1)
            past.append(d[key])
        p.row([(0,-1)]+[(j,-s) for s,j in zip(y,past)],-m*sum(y))
    return p,d
def expanded(m,ends):
    """Arbitrary proposals in {0,m/2,m} and outcomes in {0,m/3,m}. Separate epigraph model."""
    t=len(ends);p=Program();d={};gf={}
    for v in product((0,m/2,m),repeat=t):
        for z in product((0,m/3,m),repeat=t):
            past=[];g=[];f=[]
            for i in range(t):
                key=(v[:i+1],tuple(z[j] for j in range(i) if ends[j]<=i))
                if key not in d:
                    a=d[key]=p.var(0,m)
                    p.row([(a,1)]+[(b if ends[j]>i else f[j],1) for j,b in enumerate(past)],i+1)
                a=d[key]
                if (a,z[i]) not in gf:
                    g0=p.var(-m,m);f0=p.var(0,m)
                    p.row([(g0,1),(a,-1)],0)
                    p.row([(g0,1),(a,1)],2*z[i])
                    p.row([(a,1),(f0,-1)],2*z[i])
                    gf[a,z[i]]=g0,f0
                gi,fi=gf[a,z[i]];past.append(a);g.append(gi);f.append(fi)
            p.row([(0,-1)]+[(j,-1) for j in g],-sum(map(gain,v,z)))
    return p
def extend(m,ends,policy,v,z,limit):
    mean=[];acts=[];bad={};loss=0;bound=0
    for i,r in enumerate(ends):
        for j in range(i):
            if ends[j]==i:
                bad[j]=max(0,-gain(acts[j],z[j]))/mean[j] if mean[j] else Q(0)
        b=sum(policy[i,y]*prod(p if c<0 else 1-p for c,p in zip(y,badvals))
              for badvals in [tuple(bad[j] for j in sorted(bad))]
              for y in product((-1,1),repeat=len(bad)))
        a=v[i]*b/m;acts.append(a);mean.append(b)
        assert 0<=a<=v[i]
        assert sum(max(0,-gain(u,z[j])) if ends[j]<=i else u for j,u in enumerate(acts))<=i+1
        p=max(0,-gain(a,z[i]))/b if b else Q(0)
        assert 0<=p<=v[i]/m
        delta=gain(v[i],z[i])-gain(a,z[i])
        assert delta<=(1-2*p)*(m-b)
        loss+=delta;bound+=(1-2*p)*(m-b)
    assert loss<=bound<=limit
def run():
    rng=random.Random(2020);stats=Counter();rows=[]
    for t in range(1,6):
        for ends,m in product(schedules(t),(Q(2),Q(5,2),Q(3))):
            p,nodes=binary(m,ends)
            x,y=p.solve();p.verify(x,y)
            stats['binary_certificates']+=1
            value=x[0]
            assert value<=(m-1)*t and (value/t-m-2)**2<=8*m
            if ends==(t,)*t:assert value==(m-1)*t
            policy={key:x[j] for key,j in nodes.items()}
            ex=''
            if t<=3:
                g=expanded(m,ends);u,w=g.solve();g.verify(u,w);assert u[0]==value
                stats['expanded_certificates']+=1;ex=str(u[0])
                for v,z in product(product((Q(0),m/2,m),repeat=t),product((Q(0),m/3,m),repeat=t)):
                    extend(m,ends,policy,v,z,value);stats['expanded_paths']+=1
            for _ in range(6):
                v=[m*Q(rng.randrange(38),37) for i in ends]
                z=[Q(rng.randrange(-23,121),29) for i in ends]
                extend(m,ends,policy,v,z,value);stats['off_grid_paths']+=1
            rows.append([t,str(m),'.'.join(map(str,ends)),str(value),ex])
    with open(OUT/'repair_values.csv','w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['T','m','ends','binary','expanded']);w.writerows(rows)
    (OUT/'repair.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
    print(stats)
if __name__=='__main__':run()
