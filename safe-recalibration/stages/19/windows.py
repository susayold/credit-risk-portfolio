"""Exact reflected private-window audit for Appendix B. No production imports."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt
import json
from pathlib import Path
c=Counter()
for L,h,m,lag in product([2,4],[F(1),F(9),F(25),F(60)],[F(5,2),F(3)], [1,2,100]):
    eta=(m-2)/8
    # A rational upper bound on the square root is sufficient in the same proof.
    A=2*m*min(lag,2*L)+isqrt(L-1)+1
    for delta in [-1,1]:
        price=[2*eta]*L+[2*eta+delta*eta]*L
        u=[1-eta]*L+[1+eta]*L if delta>0 else [F(1)]*(2*L)
        p=[1/(2+r) for r in price];ask=[r/b for r,b in zip(u,p)]
        assert max(ask)<=m
        large=h-eta*L>=A
        total=F(0);loss=F(0);expected_R=F(0)
        for events in product([0,1],repeat=2*L):
            prev=F(0);planned=F(0);bal=F(0);prob=F(1);Rsum=F(0);diff=F(0)
            acts=[]
            for t,loss_event in enumerate(events):
                reserved=F(0)
                for i,a in enumerate(acts):
                    reserved=min(h,reserved+1-(events[i]*a if i+lag<=t else a))
                actual=min(ask[t],1+reserved);acts.append(actual)
                assert actual>=0
                planned+=1-u[t]
                if bal+1-loss_event*actual>h:c['overflow']+=1
                bal=min(h,bal+1-loss_event*actual)
                R=loss_event*(ask[t]-actual)
                xi=u[t]-loss_event*ask[t]
                z=bal-planned
                assert z==min(h-planned,prev+xi+R)
                if R:
                    c['positive_reflection']+=1
                    assert bal<=m*min(lag,2*L)
                if large:
                    assert max(0,A-z)**2<=max(0,A-prev)**2-2*max(0,A-prev)*xi+xi**2-A*R
                    c['hinge_inequality']+=1
                prev=z;Rsum+=R;diff+=(1-2*loss_event)*(ask[t]-actual)
                prob*=p[t] if loss_event else 1-p[t]
            loss+=prob*diff;expected_R+=prob*Rsum;total+=prob
            c['paths']+=1
        assert total==1 and loss<=3*eta*expected_R
        assert expected_R<=(A+2*L*m*m/A if large else 2*L)
        c['wide' if large else 'narrow']+=1
print(c)
Path('results/windows.json').write_text(json.dumps(c,sort_keys=True,indent=2)+'\n')
