from collections import Counter
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
from itertools import product
from random import Random
import csv,json
from probe import stream
from stable import Guarded,Joint
from rational import BitPolicy,BitAnytime,certificate,up,expo,gain,entropy_deriv
out=Path('results')
rng=Random(1818)
counts=Counter()
def dump(name,fields,rows):
    with (out/(name+'.csv')).open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split());w.writerows(rows)
# Exact replay with every binary64 output treated as the rational number it represents.
def attack(mode,data,h):
    n=len(data);K=2
    cls={'old':Joint,'guard':Guarded,'bit':BitPolicy}[mode]
    m=cls(K,h,0,n)
    true=F(0);bal=[F(0)]*K
    regret=F(0);records=[];first=0
    for t,(x,z) in enumerate(data):
        z=F(z)
        assert all(F(a)<=1+b for b,a in zip(bal,x))
        bal=[min(h,b+1-max(0,-gain(F(a),z))) for b,a in zip(bal,x)]
        a=F(m.update(x,[(t-1,float(data[t-1][1]))] if t else []))
        reserve=true+a
        true+=max(0,-gain(a,z))
        regret+=gain(F(x[-1]),z)-gain(a,z)
        if reserve>t+1 and not first:first=t+1
        records.append([mode,t+1,int(z),*x,str(a),str(reserve),str(true),str(F(m.cash))])
    return first,true,regret,records
rows=[];alerts={}
for name in ('old','guard','bit'):
    first,total,_,records=attack(name,stream(6,3,12),51)
    assert (total>51)==(name=='old')
    if name!='old':assert first==0
    rows+=records
    r0=attack(name,[([0,1],2)]*128,0)[2]
    r1=attack(name,[([0,1],2**60)]*128,0)[2]
    if name!='old':assert r0==r1
    alerts[name]=dict(first_violation=first,fees=float(total),regret_normal=float(r0),regret_large=float(r1))
dump('witness','variant issue z x1 x2 action reserved_after_issue true_harm internal_cash',rows)
# Repeat boundary, large-outcome and low-denominator cases, including d depending on labels.
for n in [6,13]:
    for k in [2,4]:
        for e in [F(0),F(1,2**40),F(1,3),F(1)]:
            for h in sorted({0,e*n/(k.bit_length()-1),e*n,e*n*F(3,4)}):
                a=BitPolicy(k,h,e,n)
                z=[rng.choice([F(-2**180),F(2**180),F(1,3),F(0),F(1,2**60)]) for t in range(n)]
                r=[min(n,i+1+(i%4 if z[i]>0 else 0)) for i in range(n)]
                act=[]
                for s in range(n):
                    x=[F(rng.randint(0,13),13) for _ in range(k)]
                    v=a.update(x,[(j,z[j]) for j in reversed(range(s)) if r[j]==s])
                    act.append(v)
                    actual=sum(max(0,-gain(b,z[j])) if r[j]<=s else b for j,b in enumerate(act))
                    assert actual==a.cash and actual<=s+1 and sum(a.w)==1 and min(a.w)>=0
                    assert all((a.M*b).denominator==1 for b in a.w)
                    counts['exact_decisions']+=1
                counts['regime_'+a.kind]+=1
for k in [2,4]:
    for e in [F(0),F(1,3),F(1)]:
        A=BitAnytime(k,3,e)
        d=[];z=[];v=[]
        for s in range(14):
            z.append(F(rng.choice([-3,0,1,3])))
            d.append(s+rng.randint(1,5))
            v.append(A.update([F((s+j)%4,3) for j in range(k)],[(i,z[i]) for i in range(s) if d[i]==s]))
            assert sum(a if d[i]>s else max(0,-gain(a,z[i])) for i,a in enumerate(v))<=s+1
            counts['anytime_decisions']+=1
        counts['phases']+=A.phases
for n in (3,8,32):
    for k in (1,2,3):
        for typ in range(2):
            ends=[i+1 if typ else n for i in range(n)]
            val,it=certificate(ends,k)
            exact2=min(n*n,n*k) if typ else n*n
            assert exact2<=val*val<=9*exact2
            counts['certificate_endpoints']+=1
with localcontext() as ctx:
    ctx.prec=100
    for n in (1,4,16,64):
        M=1<<(1024*(n+1)**3).bit_length()
        for j in range(32):
            x=F(rng.randrange(3*n*199+1),199)
            y=expo(x,n,M)
            err=abs(Decimal(y.numerator)/Decimal(y.denominator)-(-Decimal(x.numerator)/Decimal(x.denominator)).exp())
            assert err<=Decimal(2)/M
            counts['exp_cases']+=1
        for i in range(128):
            x=F(i,127)
            y=up(x,M)
            assert y*y>=x and (not y or (y-F(1,M))**2<x)
            counts['root_cases']+=1
# Terminal-safe multi-resource obstruction and an escape when only weak pacing is demanded.
for T in (20,32,64,128):
    for h in range(1,T//4+1):
        p=T//4
        blocks=(T-p+h-1)//h
        assert blocks*h<=T
        C=[0,0];actions=[];bits=[]
        for t in range(T):
            x=[1,1] if t<p else [2*int(((t-p)//h)%2==j) for j in (0,1)]
            assert all(x[j]<=C[j]+1 for j in (0,1))
            C=[min(h,v+1-(a if t>=p else 0)) for v,a in zip(C,x)]
            actions.append(x)
            bits.append(int(t<p))
        assert F(3,2)*(T-p)>T
        for d in [1,3,9]:
            profiles=[]
            # At least one resource actually blocks the unsafe mixture.
            for j in range(d):
                base=[F(1,4) if j==0 else F(rng.randint(0,9),10) for _ in range(T)]
                costs=[[F(v,4) if j==0 else F(rng.randint(0,10),10) for v in x] for x in actions]
                B=sum(base)
                S=sum(costs[t][((t-p)//h)%2] for t in range(p,T))
                D=max(abs(sum(costs[i][l]-base[i] for i in range(t))) for t in range(1,T+1) for l in (0,1))
                if 3*S>4*B:
                    assert D>0 and 6*T*D>B*h
                    assert F(T,8)*D/(B+D)>=F(h,50)
                    profiles.append(j)
            assert profiles
            counts['multi_resource_cases']+=1
        if h>=5:
            assert F(3,4)*(F(1,2)+F(3,8*h))<=F(1,2)
            for j in (0,1):
                c=0;delta=0
                for t in range(T):
                    fee=(1-bits[t])*actions[t][j]
                    u=min(1,h+fee-c)
                    c+=u-fee;delta+=F(fee-u,8*h)
                    assert -F(1,8)<=delta<=0
            counts['null_escape']+=1
record=dict(tests=dict(counts),witness=alerts)
print(record)
(out/'audit.json').write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
