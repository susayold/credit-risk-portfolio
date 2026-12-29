"""End-to-end attack. The environment knows true outcomes; policies only see indexed releases."""
import csv,json
from collections import Counter
from math import sqrt
from random import Random
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from joint import Joint,Anytime,gamma_cert,UpperOnly,terms

rng=Random(1701)
stats=Counter()
def sequence(n,h,e,K,kind):
    m=2+e
    z=[rng.choice([0,0,m,m,m,m*rng.random(),-1]) for _ in range(n)]
    R=[min(n,(i+1,i+1+rng.randrange(8),10*(1+i//10),n,i+1+int(5*z[(i+1)%n]/m) if z[(i+1)%n]>0 else i+1)[kind]) for i in range(n)]
    X=[]
    for s in range(n):
        c=np.zeros(K)
        for i,a in enumerate(X):
            f=a if R[i]>s else np.maximum(0,abs(z[i]-a)-abs(z[i]))
            c=np.minimum(h,c+1-f)
            assert min(c)>=-1e-8
        x=np.array([0.,min(1.,m)]+[rng.choice([m,m,0.,.5,m*rng.random()]) for j in range(K-2)])
        X.append(np.minimum(x,1+c))
    return R,z,X
def run(n,h,e,K,kind,anytime):
    R,z,X=sequence(n,h,e,K,kind)
    policy=Anytime(K,h,e) if anytime else Joint(K,h,e,n)
    actions=[];vfees=[];scaled=[];dual=[];charged=[];wc=[];target=[];spend=[];pays=[]
    def G(t,a):return abs(z[t])-abs(z[t]-a)
    def F(t,a):return max(0,-G(t,a))
    it=0;gap=0;peak=0;events=0
    for t in range(n):
        incoming=[(i,z[i]) for i in reversed(range(t)) if R[i]==t]
        a=policy.update(X[t],incoming)
        actions.append(a)
        Q=sum(F(i,v) if R[i]<=t else v for i,v in enumerate(actions))
        assert -1e-8<=a<=max(X[t])+1e-7 and Q<=t+1+1e-7
        p=policy.policy if anytime else policy
        peak=max(peak,p.peak)
        if anytime:
            assert p.N>=p.s
            continue
        assert abs(Q-p.cash)<1e-7
        if p.kind=='large':continue
        assert p.gap<=1/sqrt(t+1)+1e-7
        gap=max(gap,p.gap)
        v=p.virtual
        y=p.play*(F(t,a)-1)
        delta=p.play*(F(t,v)-F(t,a))
        assert delta>=-1e-8
        assert p.play*G(t,v)-G(t,a)+p.mu*y<=e*delta+1e-7
        if p.play and p.mu>0:
            assert sum(dual)>=-2*(2+e)*peak-1e-7
            stats['positive_price_plays']+=1
        if p.dual.raw!=p.dual.state:stats['upper_clips']+=1
        target.append(float(p.w@np.maximum(0,abs(z[t]-X[t])-abs(z[t])))-1)
        assert float(p.w@G(t,X[t]))-G(t,v)+e*p.alpha*target[-1]<=p.alpha*e*e/2+1e-8
        dual.append(y);scaled.append(delta);spend.append(p.play)
        pays.append(p.mu*y)
        assert sum(scaled)<=max([0]+list(np.cumsum(target)))+spend.count(False)+2*(2+e)*peak+1e-6
        c=np.full(K,h,dtype=float)
        for i in range(t+1):
            f=X[i] if R[i]>t else np.maximum(0,abs(z[i]-X[i])-abs(z[i]))
            c=np.minimum(h,c+1-f)
        assert np.max(abs(c-p.C))<1e-7
        if p.kind=='middle':
            Y=sum(float(w@(X[i] if R[i]>t else np.maximum(0,abs(z[i]-X[i])-abs(z[i]))))-1 for i,w in enumerate(wc+[p.w]))
            assert abs(p.Y-Y)<1e-7 and p.J>=sum(target)-1e-7
            for (i,_),(price,alpha,motion) in zip(reversed(incoming),p.pair):
                q=(t-i)+sum(i<r<=t for r in R)
                assert abs(price-alpha)<=p.h/p.B*motion+6*min(h,q)/p.B+1e-7
                stats['paired_refunds']+=1
            stats['event_peak_slack_nano']=max(stats['event_peak_slack_nano'],int(max(0,p.maxslack)*1e9))
        wc.append(p.w.copy())
    if anytime:
        if kind in [1,4]:
            twin=Anytime(K,h,e)
            for t in range(n//2):
                val=twin.update(X[t],[(i,z[i]) for i in range(t) if R[i]==t])
                assert abs(val-actions[t])<1e-10
            stats['causal_twins']+=1
        name='anytime'
        it=policy.cert_steps
        events=len(policy.history)
        stats['restarts']+=events-1
    else:
        name=policy.kind;it=policy.it if name!='large' else ''
        events=policy.events
        stats['events']+=events
    regret=max(sum(G(i,x) for i,x in enumerate(X)))-sum(G(i,a) for i,a in enumerate(actions))
    stats[name]+=1;stats['issues']+=n
    return n,K,h,e,kind,name,round(regret,6),peak,it,events
rows=[]
for n in [24,72]:
    for K in (4,8):
        for e in [.125,.5,1.]:
            for f in [0,.25,.75,1.25]:
                for kind in range(5):
                    rows.append(run(n,f*e*n,e,K,kind,False))
for h in [0.,1.,6.,14.,40.]:
    for kind in range(5):
        rows.append(run(48,h,.5,8,kind,True))
for e in (0,1/4096):
    rows.append(run(32,0.,e,4,1,False))
# attack the one-sided dual rather than relying on random shrink events
d=UpperOnly(3)
for t in range(800):
    v=d.step([] if t==0 else [(t-1,-1 if t<300 else 2)])
    stats['dual_forced_upper']+=int(d.raw>d.state)
    if t==290:assert d.state< -250 and v==0
assert stats['dual_forced_upper']>0
def check_oracle(n,k,R):
    A=np.array([[i<=s<R[i] for s in range(n)] for i in range(n)],float)
    obj=lambda p:-np.minimum(1,np.sqrt(np.maximum(0,k*(A@p)))).sum()
    cert,_=gamma_cert(R,k)
    p=np.full(n,1/n)
    sol=minimize(obj,p,bounds=[(0,1)]*n,constraints=[dict(type='eq',fun=lambda x:x.sum()-1)],method='SLSQP',options=dict(maxiter=400,ftol=1e-9))
    val=-obj(sol.x/sol.x.sum())
    assert val<=cert+2e-6 and cert<=3*val+1e-6
    stats['oracle_cases']+=1
    stats['oracle_converged']+=int(sol.success)
for n in [3,6,10,18]:
    for k in [1,2,4]:
        for _ in range(4):check_oracle(n,k,[rng.randint(i+1,n) for i in range(n)])
with open('results/runs.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow('T K h epsilon pattern branch regret peak iterations events_or_phases'.split());w.writerows(rows)
print(stats)
Path('results/policy.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
