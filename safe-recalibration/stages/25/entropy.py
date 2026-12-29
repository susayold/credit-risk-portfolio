"""Eventwise check of reflected binary entropy with delayed replays.
These are arbitrary test weights, not solutions of the simplex subproblem."""
from math import log1p,log,exp,sqrt
from random import Random
from pathlib import Path
from collections import Counter
import sys,json
cnt=Counter()
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def test(n,h,seed):
    B=h*sqrt(2);rng=Random(seed);Y=J=0.
    def slope(x):return 2/(1+exp(-x/B))
    def phi(z,j):
        x=(Y-j+z)/B
        return j+2*B*(max(x,0)+log1p(exp(-abs(x)))-log(2))
    def weights():
        if seed%3==0:
            j=rng.randrange(4);return [float(i==j) for i in range(4)]
        v=[rng.randrange(1,31) for j in range(4)]
        return [a/sum(v) for a in v]
    w=[weights() for _ in range(n+1)]
    A=[];C=[0]*4;ev=[[] for i in range(n)];charge=[]
    prev=0;terms=drift=energy=0.
    for i in range(n):
        v=w[i];u=w[max(0,i-1)];t=w[i+1]
        for a,z in ev[i]:
            P=phi(dot(v,C),J)
            fees=[max(0,abs(z-x)-abs(z)) for x in A[a]]
            Y+=dot(w[a],fees)-dot(w[a],A[a]);charge[a]=fees
            C=[0]*4
            for row in charge:C=[min(h,x+1-y) for x,y in zip(C,row)]
            gap=sum(abs(x-y) for x,y in zip(w[a],v));drift+=gap
            assert phi(dot(v,C),J)<=P+6*gap+1e-9
            cnt['refunds']+=1
        x=[0 if i<2 or i%3!=j else 3 for j in range(3)]+[1]
        A.append(x);charge.append(x)
        r=i+rng.choice([1,2,7,n])
        if r<n:ev[r].append((i,rng.choice([0,2])))
        price=slope(Y-J+dot(u,C))
        P=phi(dot(v,C),J)
        C1=[min(h,a+1-b) for a,b in zip(C,x)]
        assert min(C1)>=0
        Y+=dot(v,C)-dot(v,C1);C=C1
        assert abs(phi(dot(v,C),J)-P)<1e-9
        e=sum((a-b)**2/(a+b+.5) for a,b in zip(v,t))
        lin=price*(dot(t,C)-dot(v,C))
        assert phi(dot(t,C),J)-P<=lin+h*h*(prev+2*e)/(4*B)+1e-9
        new=max(J,Y)
        cnt['crossings']+=int(new>J)
        assert phi(dot(t,C),new)<=phi(dot(t,C),J)+1e-9
        J=new;prev=e;terms+=lin;energy+=e;cnt['issues']+=1
    assert J<=2*B*log(2)+6*drift+terms+.75*h*h*energy/B+1e-8
    cnt['streams']+=1
for n in (16,64,144):
    for h in (2,sqrt(n),n):
        for seed in range(16):test(n,h,seed)
print(cnt)
(Path(sys.argv[1])/'entropy.json').write_text(json.dumps(cnt,sort_keys=True,indent=2)+'\n')
