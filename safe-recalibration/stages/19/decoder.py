"""Numerical experiment on a legal reserve-then-rotate stream. The proof is analytic."""
import math,csv,statistics,random
from pathlib import Path
def run(T,m,seed):
    rng=random.Random(seed)
    h=T**.75
    rho=4*h/(4*h+m)
    eta=math.sqrt(8*math.log(4)/T)
    p0=1/math.sqrt(2*m)
    c=(math.sqrt(m)-math.sqrt(2))**2
    score=[0.]*4;credit=[0.]*3;total=raw=gc=sc=ga=sa=0.
    U=last=W=0.
    for t in range(T):
        j=t%3
        x=[m*int(t>=2 and i==j) for i in range(3)]
        assert all(a<=b+1 for a,b in zip(x,credit))
        M=max(score);w=[math.exp(eta*(v-M)) for v in score]
        u=rho*m*(w[3]+w[j])/sum(w) if t>=2 else 0.
        a=min(u,t+1-gc)
        # Immediate-label specialization of the symmetric scalar price in Sec. 7.
        theta=math.sqrt(t+1)+W
        H=theta+m+2
        U=min(H,max(-H,U));p=min(1.,max(0.,U/theta))
        if t:W+=abs(last-p)
        last=p
        play=t+1-sc>=m
        b=2*u/(2+m*p) if play else 0.
        assert gc+a<=t+1+1.e-8 and sc+b<=t+1+1.e-8
        sign=-1 if rng.random()<p0 else 1
        cost=[]
        for i,X in enumerate(x):
            f=X if sign<0 else 0.
            v=min(1,h-credit[i]+f)
            credit[i]+=v-f
            cost.append(.5+(f-v)/(8*h))
        assert rho*sum(v*r for v,r in zip(w,cost+[cost[j]]))/sum(w)<=.5+1e-9
        raw+=sign*u;ga+=sign*a;sa+=sign*b
        gc+=a if sign<0 else 0
        sc+=b if sign<0 else 0
        U+=int(play)*((b if sign<0 else 0)-1)
        total+=(sign*u+3*rho)/6
        for i,X in enumerate(x+[x[j]]):score[i]+=(X*sign+3)/6
    cap=math.log(4)/eta+eta*T/8+T*(1-rho)
    assert max(score)-total<=cap+1e-7
    best=6*max(score[:3])-3*T
    return [T,m,seed,*[round(v,7) for v in (T*c,max(score[:3])-total,cap,raw-ga,raw-sa,best-ga,best-sa)]]
fields='T m seed linear_term encoded_regret encoded_upper greedy_loss price_loss greedy_regret price_regret'.split()
with open('results/repair.csv','w') as f,open('results/repair_means.csv','w') as g:
    w=csv.writer(f,lineterminator='\n');s=csv.writer(g,lineterminator='\n')
    w.writerow(fields);s.writerow(fields[:2]+['seeds']+fields[3:])
    for T in (256,2048,8192):
        for m in (2,2.5,3):
            rows=[run(T,m,seed) for seed in range(1900,1912)]
            w.writerows(rows)
            s.writerow([T,m,len(rows)]+[round(statistics.mean(v),4) for v in list(zip(*rows))[3:]])
