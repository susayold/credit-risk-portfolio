"""Independent audit of the reachability and accounting in GD19 Proposition 16."""
import json,csv
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
from collections import Counter
from itertools import product
getcontext().prec=60
def dec(x):return D(x.numerator)/D(x.denominator)
def g(a,z):return abs(z)-abs(z-a)
O=Path('results');c=Counter()
def tree(T,m,h):
    """Traverse the whole label tree, using exact credit arithmetic and 60-digit Hedge."""
    eta=(8*D(4).ln()/T).sqrt();rho=4*h/(4*h+m)
    bound=(D(T)*D(4).ln()/2).sqrt()+T*dec(1-rho)
    worst=D('-Infinity');gap=D('Infinity');checks=0
    def rec(t,bal,offset,tot,enc,raw):
        nonlocal worst,gap,checks
        if t==T:
            r=max(tot)-enc
            worst=max(worst,r)
            margin=raw-(6*tot[-1]-3*T-6*bound)
            gap=min(margin,gap)
            assert r<=bound+D('1e-49') and margin>=-D('1e-49')
            checks+=1;return
        s=t%3
        x=[m if t>=2 and j==s else F(0) for j in range(3)]
        assert all(u<=1+b for u,b in zip(x,bal))
        w=[(eta*a).exp() for a in tot];Z=sum(w)
        mass=[dec(rho)*(w[j]+int(j==s)*w[3])/Z for j in range(3)]
        v=sum(wj*dec(u) for wj,u in zip(mass,x))
        for z in (F(0),m/3,m):
            costs=[];rew=[];new=[];off=[]
            for a,b,o in zip(x,bal,offset):
                y=g(a,z);f=max(F(0),-y)
                credit=min(F(1),h+f-b)
                new.append(b+credit-f)
                assert 0<=credit<=1 and 0<=new[-1]<=h
                cost=F(1,2)+(f-credit)/(8*h)
                reward=(y+3)/6
                assert 0<=reward<=1 and 0<=cost<=1 and reward<=3*cost
                assert rho*cost<=F(1,2)
                off.append(o+cost-F(1,2))
                assert off[-1]==-new[-1]/(8*h) and -F(1,8)<=off[-1]<=0
                costs.append(dec(cost));rew.append(dec(reward))
            e=sum(a*b for a,b in zip(mass,rew))
            assert sum(a*b for a,b in zip(mass,costs))<=D('.5')+D('1e-49')
            delta=g(v,dec(z))
            assert delta>=6*e-3*dec(rho)-D('1e-49')
            c['edges']+=1
            rec(t+1,new,off,[u+r for u,r in zip(tot,rew+[rew[s]])],enc+e,raw+delta)
    rec(0,[F(0)]*3,[F(0)]*3,[D(0)]*4,D(0),D(0))
    c['leaves']+=checks
    return [T,str(m),str(h),checks,*[format(i,'.9f') for i in (worst,bound,gap)]]
def run():
    with open(O/'source.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T m h streams largest_encoded_regret_to_four B minimum_margin'.split())
        for m,h in product((F(2),F(5,2),F(3)),(F(2),F(5,2),F(7))):
            w.writerow(tree(7,m,h))
    for m in (F(2),F(9,4),F(5,2),F(11,4),F(3)):
        for u,v in product(range(17),repeat=2):
            prop=m*u/16;lam=m*v/16;a=2*prop/(2+lam)
            # All breakpoints of g(prop)-g(a)+lambda*(fee(a)-1) in z.
            for z in set([F(-1),F(0),a/2,a,prop/2,prop,m,m+1]):
                cost=max(0,-g(a,z))
                rhs=lam*(m-2-lam)/(2+lam)
                assert g(prop,z)-g(a,z)+lam*(cost-1)<=rhs
                assert (m+2-rhs)**2>=8*m and rhs<m+2
                c['scalar_points']+=1
    # Counterexamples to three tempting extensions.
    assert F(3)>1+F(3,2) # h below 2, first active reservation at m=3.
    assert F(1,2)+(3-1)/F(16)>F(1,2) # removing null can break the round budget
    assert g(0,0)-g(1,0)>-(3-1) # replaying full binary action at proposal zero
    # A strict large-T certificate. log 4 < 7/5 by the first six terms of exp.
    from math import factorial
    assert sum(F(7,5)**i/factorial(i) for i in range(6))>4
    assert F(49,10)**2>24 # 5-2 sqrt(6) > 1/10
    assert 10000*F(7,5)/2<84**2 and F(30000,4003)<F(15,2)
    floor=1000-6-6*(84+F(15,2))
    assert floor==445
    c['strict_lower_threshold_T10000_m3_h1000']=int(floor)
    c['failed_relaxations']=3
    print(c)
    (O/'source.json').write_text(json.dumps(c,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':run()
