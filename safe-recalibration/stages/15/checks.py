from fractions import Fraction as F
from math import sqrt
from itertools import product
from functools import lru_cache
from pathlib import Path
from random import Random
import csv,json
from near import Near, Prefix

rng=Random(151529)
out=Path("results")
out.mkdir(exist_ok=True)
report={}
def table(name,fields,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)

def gain(z,a):return abs(z)-abs(z-a)
def grid():
    total=0
    for ep in map(F,['0','1/4096','1/32','1/3','1']):
        m=2+ep
        for i,j in product(range(17),repeat=2):
            u=m*i/16
            lam=m*j/16
            a=2*u/(2+lam)
            for z in [-m,0,a/2,u/2,a,u,m,2*m]:
                assert gain(z,u)-gain(z,a)+lam*(max(0,-gain(z,a))-1)<=lam*(ep-lam)/(2+lam)<=ep**2/8
                total+=1
    report['exact_shrink']=total
    rows=[]
    for t in range(1,11):
        T=2**(8*t)
        for power in (1,2,3,4):
            ep=F(1,2**(power*t))
            rows.append((T,str(F(power,8)),ep,2**(4*t),ep**2*T,ep**2*2**(4*t)))
    table('scales','T exponent epsilon Gamma_immediate_k1 extra extra_over_Gamma',rows)

def releases(n,kind):
    return [[i+1, min(n,10*(i//10+1)),min(n,i+rng.randrange(1,26)),n][kind] for i in range(n)]
def replay():
    rows=[]
    for n,K,ep,kind in product([16,57,129],[2,5],[0,1/1024,1/16,0.5,1],range(4)):
        m=2+ep
        r=releases(n,kind)
        X=[[m]+[m*rng.random() for _ in range(K-1)] for _ in r]
        z=[rng.choice([-1,0,0,0,m,rng.random()*m]) for _ in r]
        def run(stop):
            A=Near(K,m);actions=[];ys=[];ps=[]
            for t in range(stop):
                a,play,u,lam=A.update(X[t],[(i,z[i]) for i in range(t) if r[i]==t])
                actions.append(a)
                fees=[v if r[i]>t else max(0,-gain(z[i],v)) for i,v in enumerate(actions)]
                assert abs(sum(fees)-A.cash)<1e-7 and sum(fees)<=t+1+1e-7
                fee=max(0,-gain(z[t],a))
                y=play*(fee-1)
                assert play*gain(z[t],u)-gain(z[t],a)+lam*y<=ep**2/8+1e-9
                ys.append(y);ps.append(lam/m)
                # independent explicit movement sums, including censored intervals
                W=sum(min(1,sqrt(sum((ps[j+1]-ps[j])**2 for j in range(i,min(r[i],t))))) for i in range(t))
                assert abs(W-A.dual.W)<1e-7
            return actions,ys,ps
        a,y,p=run(n)
        assert run(n//2)[0]==a[:n//2]
        R=max(sum(y[:v]) for v in range(n+1))-sum(b*c for b,c in zip(y,p))
        rows.append((n,K,ep,kind,round(R,7),sum(x==0 for x in a)))
    table('replay','T K epsilon pattern prefix_regret zero_actions',rows)
    report.update(streams=len(rows),issues=sum(x[0] for x in rows))
    P=Prefix(3)
    counts=[0,0]
    for t in range(512):
        p=P.step([] if not t else [(t-1,2 if t<180 else -1)])
        if P.raw!=P.state:counts[int(p)]+=1
    assert min(counts)>0
    report['dual_saturations']=counts

def reflection():
    count=active=0
    for L,h,ep,kind in product((16,64,256),(2,16,64,512),(.125,.5,1.),range(4)):
        eta=ep/8;m=2+ep
        n=2*L
        if eta*L>h/4:continue
        r=releases(n,kind)
        peak=max(sum(r[i]>t for i in range(t+1)) for t in range(n))
        A=2*m*peak+sqrt(L)
        valid=A<=h-eta*L
        active+=int(valid)
        steps=[];bad=[]
        true=target=0.
        for t in range(n):
            c=0.
            for j,a in enumerate(steps):
                c=min(h,c+1-a*(bad[j] or r[j]>t))
                assert c>=-1e-7
            u=1+(-eta if t<L else eta)
            price=2*eta if t<L else 2.25*eta
            plan=u*(2+price)
            a=min(c+1,plan)
            X=rng.random()<1/(2+price)
            steps.append(a);bad.append(X)
            R=X*(plan-a)
            temp=true-target+u-X*plan
            true=min(h,true+1-a*X);target+=1-u
            assert true>=-1e-7 and (R<1e-10 or true<=m*peak+1e-8)
            if valid:assert (true-target-A)**2<=(temp-A)**2-A*R+1e-7
        count+=1
    report.update(reflected_windows=count,quadratic_windows=active)

@lru_cache(None)
def fair(a):
    return F(sum(abs(sum(v*s for v,s in zip(a,b))) for b in product((-1,1),repeat=len(a))),2**len(a))
def partitions():
    worst=0.;count=0
    for n in range(1,9):
        for mask in range(2**(n-1)):
            ends=[0]+[j for j in range(1,n) if (mask>>(j-1))&1]+[n]
            lengths=tuple(v-u for u,v in zip(ends,ends[1:]))
            V=fair(lengths)
            assert 2*V**2>=sum(a*a for a in lengths)
            for s in product((-1,1),repeat=n):
                sq=x=0;g=0.
                for u,v in zip(ends,ends[1:]):
                    for t in range(u,v):
                        g+=s[t]*min(1,max(-1,x/sqrt(2*(sq+(t-u+1)**2))))
                    x+=sum(s[u:v]);sq+=(v-u)**2
                assert abs(x)-g<=sqrt(2*sq)+1e-10
                worst=max(worst,float((abs(x)-g)/V))
                count+=1
    report.update(partition_paths=count,partition_max_observed=round(worst,9))
    # after an opposite pair choose two more signs (zero weights on stopped paths)
    assert F(3,2)/((fair((1,1))+fair((1,1,1,1)))/2)==F(6,5)
    rows=[]
    for _ in range(80):
        weights=[[rng.randint(1,8) for _ in range(2**j)] for j in range(6)]
        num=den=0
        for path in product((-1,1),repeat=6):
            a=[];j=0
            for t,v in enumerate(path):
                a.append(weights[t][j]);j=2*j+int(v==1)
            num+=abs(sum(x*y for x,y in zip(a,path)))
            den+=fair(tuple(a))
        assert num<=2*den
        rows.append((F(num,64),den/64,num/den))
    table('dyadic','coupled decoupled ratio',rows)

def trees():
    # finite fair trees. A release hazard can depend on the current newly exposed bit.
    stats=[0]*4
    for rep in range(36):
        n=8
        X=[None]*n+[[rng.choice([-1,1]) for j in range(2**n)]]
        for t in reversed(range(n)):X[t]=[(a+b)/2 for a,b in zip(X[t+1][::2],X[t+1][1::2])]
        hazards=[[rng.getrandbits(t+1) for j in range(2**(t+1))] for t in range(n)]
        num=cost=switches=peak=big=slack=mass=smalllow=excluded=0.
        for leaf in range(2**n):
            path=[leaf>>(n-j) for j in range(n+1)]
            x=[X[j][k] for j,k in enumerate(path)]
            R=[next((t+1 for t in range(i,n) if hazards[t][path[t+1]]>>i&1),n) for i in range(n)]
            w=[];Q=[];Y=[0];mode=[];high=False
            for t in range(n):
                w.append(max(w[-1] if w else 0,sum(R[i]>t for i in range(t+1))))
                if (not high and abs(x[t])>=.25) or (high and abs(x[t])<.125):high=not high
                mode.append(high)
                d=x[t+1]-x[t]
                Q.append(d*d if abs(d)<=.25 else 0.)
                Y.append(Y[-1]+(d if abs(d)<=.25 else 0))
                big+=w[-1]*(d*d-Q[-1])
                slack+=(w[-1]-(w[-2] if t else 0))*x[t]**2
                if not high:smalllow+=w[-1]*Q[-1]
                if t and high!=mode[t-1]:switches+=w[-2]
            peak+=w[-1]
            for i,r in enumerate(R):
                num+=abs(x[r]-x[i])
                end=next((t for t in range(i+1,r) if mode[t]!=mode[i]),r)
                if end<r:excluded+=2
                r=end
                cost+=abs(Y[r]-Y[i])
                mass+=sqrt(sum(Q[i:r]))
            stats[0]+=1
        assert switches<=65*peak and excluded<=2*switches
        assert num<=cost+excluded+8*big+1e-7
        assert cost<=sqrt(2)*mass+1e-7
        assert smalllow<=91*peak/96+1e-7
        stats[1]+=int(excluded>0);stats[2]+=int(big>0);stats[3]+=int(slack>0)
    report['tree_paths_and_nonempty_tests']=stats
    # asymmetric, independent check of truncated centering and moment budget
    count=0
    for a in range(-8,9):
        for b in range(a+1,9):
            for j in range(1,8):
                p=F(j,8);x=(a*p+b*(1-p))/8
                ds=[F(a,8)-x,F(b,8)-x]
                E=lambda f:p*f(ds[0])+(1-p)*f(ds[1])
                c=E(lambda d:d*(abs(d)<=F(1,4)))
                Y=lambda d:d*(abs(d)<=F(1,4))-c
                assert E(lambda d:abs(d-Y(d)))<=8*E(lambda d:d*d*(abs(d)>F(1,4)))
                for d in ds:
                    A=6*x*x+4*x*d+d*d
                    assert 0<=A<=6
                    if max(abs(x),abs(d))<=F(1,4):assert A<=F(11,16)
                count+=1
    report['asymmetric_nodes']=count

def constants():
    c=F(5,96*128)
    rho=c/276
    gap=rho**4/(6+rho**4)
    assert gap<c/4 and gap>F(7,10**25)
    report.update(c=str(c),rho=str(rho),relative_gap=str(gap),decimal_gap=float(gap))
    assert F(64,127)+F(1,128)<1
    assert F(6)-F(11,16)>5
    assert F(5,96)<=1-F(5,1)/(6-F(11,16))
for f in (grid,replay,reflection,partitions,trees,constants):f()
(out/'checks.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(report)
