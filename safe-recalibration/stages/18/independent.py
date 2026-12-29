"""Adversarial checks. Independent absolute errors and triangular replay from issue zero."""
from fractions import Fraction as Q
from collections import Counter
from random import Random
from itertools import product
from pathlib import Path
import json
import rational as R
count=Counter()
rng=Random(181801)

def fee(a,z):
    return max(Q(0),abs(z-a)-abs(z))
def check(n,K,h,e,delay,anytime=False):
    alg=R.BitAnytime(K,h,e) if anytime else R.BitPolicy(K,h,e,n)
    xs=[];zs=[];ends=[];actions=[]
    for t in range(n):
        events=[(i,zs[i]) for i in range(t) if ends[i]==t]
        if len(events)>1:count['batches']+=1
        avail=[]
        for j in range(K):
            c=Q(0)
            for i in range(t):
                a=xs[i][j]
                c=min(h,c+1-(fee(a,zs[i]) if ends[i]<=t else a))
                assert c>=0
            avail.append(min(2+e,1+c))
        x=[v if (j+t//3)%2 else Q(rng.randrange(4),3)*v for j,v in enumerate(avail)]
        if t%11==0:x=[Q(0)]*K
        z=rng.choice([Q(0),Q(3),Q(1,3),-Q(2)**130,Q(2)**130,min(x)/2])
        r=[t+1,5*(1+t//5),n,t+rng.randint(1,6)][delay]
        a=alg.update(x,events[::-1])
        assert isinstance(a,Q) and 0<=a<=max(x)
        xs.append(x);zs.append(z);ends.append(r);actions.append(a)
        cost=sum(fee(y,zs[i]) if ends[i]<=t else y for i,y in enumerate(actions))
        assert cost<=t+1
        count['anytime' if anytime else alg.kind]+=1
        count['nontrivial_advice']+=int(max(x)>1)
        if not anytime:
            assert cost==alg.cash
            assert alg.W>=0 and alg.Wd>=0
            count['saturated_pending']+=sum(v[-2]>=1 for v in alg.live.values())
            count['price_positive']+=alg.p>0
            count['grid_transfers']+=alg.steps
            alg.steps=0
for delay,e in product(range(4),[Q(1),Q(1,3)]):
    for h in [Q(0),6*e,6*e+Q(1,2**80),9*e,12*e-Q(1,2**80),12*e]:
        check(12,4,h,e,delay)
    check(13,4,Q(2),e,delay,True)
for e in [Q(0),Q(1)]:
    check(36,2,2**150,e,2)
    check(3,17,1,e,1)
# For partition blocks of lengths b, k=1, a maximizer places mass b^2/sum(b^2)
# at each block's last point. Cauchy-Schwarz gives the matching upper bound.
for blocks in [[1,2,3],[2,4,6,1],[1]*15+[3],[2,2,15,1,1],[1,5]*4,[1]*39+[8]]:
    ends=[]
    for b in blocks:ends.extend([len(ends)+b]*b)
    obj=sum(i*i for i in blocks)
    val,n=R.certificate(ends,1)
    assert obj<=val*val<=9*obj
    count['partition_certificates']+=1
    count['certificate_updates']+=n
# Probe sign changes immediately adjacent to both clipping faces.
for s in [1,2,64,127]:
    for upper in [True,False]:
        m=Q(3);theta=R.up(s,2**25);peak=s
        H=theta+m*peak+2
        for raw in [H,-H,H+Q(1,2**80),-H-Q(1,2**80),Q(0)]:
            p,v=R.prefix(upper,theta,m,peak,raw,[(Q(i%2),Q(1,s)) for i in range(s-1)],s)
            if raw>=H: assert p==1 and v==H
            if raw<=-H:assert p==0 and v==(raw if upper else -H)
            count['face_tests']+=1
print(count)
Path('results/independent.json').write_text(json.dumps(count,sort_keys=True,indent=2)+'\n')
