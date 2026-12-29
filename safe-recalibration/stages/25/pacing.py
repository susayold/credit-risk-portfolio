"""Fractional Algorithm 3 on issue/refund events, resource per prefix.
Floating point diagnostic only. Includes terminal releases for analysis.
The scalar cash repair of Lemma 11 is not part of this controller test."""
from math import sqrt,exp,log,log1p
import sys,csv,random
from pathlib import Path
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def soft(x):
    m=max(x);v=[exp(a-m) for a in x];z=sum(v);return [u/z for u in v]
def norm(x,y):return sum(abs(a-b) for a,b in zip(x,y))
def gain(x,z):return abs(z)-abs(x-z)
def test(T,cal,seed):
    K=4;H=sqrt(T);E=2*T;lam=2
    rx=sqrt((9*E+H*H/4*log(E+1))/log(K));rv=H*H/(4*rx)
    rng=random.Random(seed);delay=random.Random(seed+9)
    A=[];Z=[];events=[[] for _ in range(T+1)]
    for i in range(T):
        A.append([0 if i<2 or i%3!=j else 3 for j in range(3)]+[1])
        Z.append(rng.choice([0,0,.25,1.75,3]))
        if seed==4:
            A[-1]=[0 if i%2==0 else 2,1,1,1]
            Z[-1]=0
        r={'next':i+1,'batch':8*(i//8+1),'hidden':i+delay.randint(1,15),'censored':T if i%4==0 else i+1}[cal]
        events[min(T,r)].append(i)
    C=[0.]*K;R=[0.]*K;Y=J=0.;history=[];charges=[]
    prev=None;w0=[];indices=[];drift=B=0.;actual=[];peak=move=residual=0
    def controller():
        nonlocal residual
        # identical suffix resources grouped by multiplicity
        t=len(history)
        states=history+([(C,Y)] if t<E else [])
        w=[1/K]*K
        for it in range(60):
            logits=[lam*(y+dot(w,c))/(8*rv) for c,y in states]
            if t<E:logits[-1]+=log(E-t)
            v=soft([0.]+logits)[1:]
            new=soft([(R[j]+lam*sum(p*c[j] for p,(c,y) in zip(v,states))/8)/rx for j in range(K)])
            gap=norm(new,w)
            if gap<1e-13:break
            w=new
        assert gap<1e-12
        residual=max(residual,gap)
        return new
    def event(row,reward):
        nonlocal C,Y,J,R,prev,move
        w=controller()
        if prev is not None:move=max(move,norm(prev,w));assert move<=12/rx+1e-9
        prev=w
        if isinstance(row,int):charges[row]=[max(0,-gain(x,Z[row])) for x in A[row]]
        else:charges.append(row)
        nxt=[0.]*K
        for X in charges:nxt=[min(H,c+1-x) for c,x in zip(nxt,X)]
        assert min(nxt)>=0
        d=[c-b for c,b in zip(C,nxt)]
        assert max(map(abs,d))<=3+1e-9
        Y+=dot(w,d);J=max(J,Y);C=nxt
        history.append((C,Y))
        R=[r+(v-dot(w,reward))/6 for r,v in zip(R,reward)]
        return w
    for t,ev in enumerate(events):
        for i in ev:
            r=event(i,[gain(x,Z[i]) for x in A[i]])
            drift+=norm(w0[i],r);B+=min(2,12*(len(history)-indices[i])/rx)
            actual[i]=max(0,-gain(dot(w0[i],A[i]),Z[i]))
        if t==T:break
        w=event(A[t],[0]*K);w0.append(w);indices.append(len(history))
        actual.append(dot(w,A[t]));peak=max(peak,sum(actual)-t-1)
        assert peak<=J+3*drift+1e-8
    assert len(history)==E and drift<=B+1e-8
    terminal=6*max(R)+1.5*J
    bound=6*(rx*log(K)+rv*log(E+1)+9*E/rx)
    original=max(sum(gain(a[j],z) for a,z in zip(A,Z)) for j in range(K))-sum(gain(dot(w,a),z) for w,a,z in zip(w0,A,Z))
    assert original<=6*max(R)+3*drift+1e-7 and terminal<=bound+1e-8
    return [T,cal,seed,*[round(x,8) for x in [original,peak,J,drift,B,move,terminal,bound]],f'{residual:.2e}']
if __name__=='__main__':
    with (Path(sys.argv[1])/'pacing.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T schedule seed raw_regret raw_peak_excess J drift drift_bound max_step lhs potential_bound fixedpoint_residual'.split())
        for n in (16,64):
            for cal in ('next','batch','hidden','censored'):
                for seed in range(5):w.writerow(test(n,cal,seed))
