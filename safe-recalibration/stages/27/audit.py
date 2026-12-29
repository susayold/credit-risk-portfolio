"""Independent reconstruction from event traces, without grouped gradients."""
import sys,csv,math,json,itertools,random
from collections import Counter
from pathlib import Path
from event27 import Epoch,Anchored,Event,Q,gain
from run import run,blocks
out=Path(sys.argv[1]);tot=Counter();mx=Counter()
def dot(a,b):return math.fsum(x*y for x,y in zip(a,b))
def diff(a,b):return [x-y for x,y in zip(a,b)]
def l1(a,b):return sum(map(abs,diff(a,b)))
def soft(v):
    a=[math.exp(x-max(v)) for x in v]
    return [x/sum(a) for x in a]
def F(x,B):return 2*B*(max(x/B,0)+math.log1p(math.exp(-abs(x/B)))-math.log(2))
def check(cls,X,Z,ends,h,m):
    T=len(X);K=len(X[0]);k=K.bit_length()-1
    legacy=cls==Event;anc=cls==Anchored
    a=cls(K,h,m,T,True,True) if legacy else cls(K,h,m,True)
    acts=[];events=[]
    for t,x in enumerate(X):
        ev=[(i,Z[i]) for i in range(t) if ends[i]==t]
        events+=ev+[(t,None)]
        acts.append(a.update(x,ev[::-1]))
        cash=sum(max(0,-gain(y,Z[i])) if ends[i]<=t else y for i,y in enumerate(acts))
        assert a.cash.c==cash<=t+1 and 0<=acts[-1]<=max(x)
    pre=acts[:];events.extend((i,Z[i]) for i in range(T) if ends[i]==T)
    if legacy:a.complete_for_audit(Z)
    else:a.complete(Z)
    assert len(a.trace)==len(events)==2*T and pre==acts
    w=[r[2] for r in a.trace]+[[1.]+[0.]*(K-1)]
    ee=[sum((x-z)**2/(x+z+2/K) for x,z in zip(u,v)) for u,v in zip(w,w[1:])]
    starts={i:t for t,(i,z) in enumerate(events) if z is None}
    stops={i:t for t,(i,z) in enumerate(events) if z is not None}
    # Both projections between the event and issue clocks.
    for t in range(2*T):
        s=max(i for i in starts if starts[i]<=t)
        for i in range(T):
            if starts[i]<=t<=stops[i]:assert i<=s<ends[i]
            if i<=s<ends[i]:assert starts[i]<=starts[s]<=stops[i]
    B=float(h)*math.sqrt(k);eps=float(m)-2;size=max(1,math.ceil(h*h))
    cutoff=size;epoch=0;prefix=0;A0=0.;cash_record=0.
    motion=price=rem=WT=0.;rawreg=[0.]*K
    for t,(i,z) in enumerate(events):
        row=a.trace[t]
        assert row[:2]==(i,z)
        if cls==Epoch and t==cutoff:
            epoch+=1;size*=2;cutoff+=size;prefix=t
        if t==prefix:
            C=[float(h) if cls==Epoch else 0.]*K
            hist={};R=[0.]*K;Y=J=Z0=0.;S=[0.]*K
            scale=math.sqrt(size/k) if cls==Epoch else max(math.sqrt(T),float(h))/math.sqrt(k)
            rv=float(h*h)/(16*scale)
            A0=2*C[0]/(1+math.exp(-C[0]/B));A=[A0]*K
            sumq=0.;rege=[0.]*K
        u=Y-J+dot(w[t],C)
        gam=2/(1+math.exp(-u/B))
        if anc:
            assert list(map(float,row[3]))==C
            W=0.;H=[0.]*K
            for j in starts:
                lo=starts[j];hi=min(stops[j]+1,t-1)
                q=sum(ee[lo:hi]) if hi>lo else 0.
                W+=min(1.,math.sqrt(q))
                if lo<t<=stops[j] and q<1:
                    for l in range(K):
                        v=w[t][l]-w[lo][l];b=(w[lo][l]+1/K)*math.sqrt(1/(lo+1)+q)
                        H[l]+=v*(abs(v)+2*b)/(abs(v)+b)**2
            th=math.sqrt((t+1)/k)+W/k+eps*float(h)/math.sqrt(k)
            g=[r+eps*gam*c+6*b-th*(1+math.log(x+1/K)) for r,c,b,x in zip(R,C,H,w[t])]
            gap=(max(g)-dot(w[t],g))*math.sqrt(t+1)
            mx['scaled_gap']=max(mx['scaled_gap'],gap);assert gap<=.800001
            motion+=dot(H,diff(w[t+1],w[t]))
        else:
            # Recover both softmax equations from cumulative cost deviations.
            v=soft([0.,2*(Z0-dot(w[t],S))/rv])[1]
            res=l1(w[t],soft([(r/32-2*v*b)/scale for r,b in zip(R,S)]))
            assert res<1e-10
            mx['KL_residual']=max(mx['KL_residual'],res)
            if t>prefix:assert scale*l1(w[t-1],w[t])<=12+1e-8
            if cls==Epoch:
                assert row[-1]==epoch
                if stops[i]==t and starts[i]<prefix:tot['cross_epoch_labels']+=1
            if legacy:assert abs(row[-1]-gam)<1e-9
        gains=[0]*K if z is None else [gain(x,z) for x in X[i]]
        if z is None:hist[i]=X[i]
        elif i in hist:hist[i]=[max(0,-g) for g in gains]
        rc=[h if cls==Epoch else Q(0)]*K
        for x in hist.values():
            rc=[min(h,y+1-b) for y,b in zip(rc,x)];assert min(rc)>=0
        prev=C;C=list(map(float,rc));d=diff(prev,C)
        assert C==row[3 if legacy else 4]
        Y+=dot(w[t],d);J=max(J,Y)
        if not legacy:
            assert abs(Y-row[8])+abs(J-row[9])<1e-8
        R=[x+float(y) for x,y in zip(R,gains)]
        rawreg=[x+float(b)-dot(w[t],gains) for x,b in zip(rawreg,gains)]
        if anc:
            term=gam*dot(C,diff(w[t+1],w[t]))
            price+=term;rem+=float(h)**2*ee[t]/(4*B)
            after=J+F(Y-J+dot(w[t+1],C),B)
            assert after<=row[7]+F(u,B)+term+float(h)**2*ee[t]/(4*B)+1e-8
            assert J<=price+rem+2*B*math.log(2)+1e-8
        else:
            new=[gam*c for c in C];dd=diff(A,new);A=new
            assert max(map(abs,dd))<=13.5000001
            if legacy:assert l1(row[4],dd)<1e-8
            S=[x+b/32 for x,b in zip(S,dd)];Z0+=dot(w[t],dd)/32
            assert max(map(abs,S))<=float(h)/16+1e-8
            if Z0< -1e-8:tot['negative_Z_prefixes']+=1
            if t>prefix:sumq+=l1(w[t],w[t-1])**2
            assert J<=F((float(h) if cls==Epoch else 0),B)+32*Z0+dot(w[t],A)-A0+2*B*math.log(2)+float(h)**2*sumq/(4*B)+1e-8
            rege=[x+float(b)-dot(w[t],gains) for x,b in zip(rege,gains)]
            for j in range(K):
                assert rege[j]+eps*32*(Z0-S[j])<=32*(scale*math.log(K)+rv*math.log(2)+9*(t-prefix+1)/scale)+1e-8
        if t+1==2*T or (cls==Epoch and t+1==cutoff):cash_record+=J
        tot['events']+=1
    D=sum(l1(w[starts[i]],w[stops[i]]) for i in starts)
    assert abs(a.drift-D)<1e-7
    actual=max(sum(gain(x[j],z) for x,z in zip(X,Z)) for j in range(K))-sum(gain(v,z) for v,z in zip(a.proposals,Z))
    assert actual<=max(rawreg)+float(m)*D+1e-7
    assert max(sum(max(0,-gain(v,z))-1 for v,z in zip(a.proposals[:n],Z)) for n in range(T+1))<=cash_record+float(m)*D+1e-7
    if anc:
        WT=sum(min(1,math.sqrt(sum(ee[starts[i]:stops[i]+1]))) for i in starts)
        plus=sum(l1(w[starts[i]],w[stops[i]+1]) for i in starts)
        assert plus<=motion+20*WT+4*math.sqrt(2*T)+1e-8
        assert D<=plus+sum(l1(w[t],w[t+1]) for t in stops.values())+1e-8
    tot['paths']+=1
    return pre,a.proposals
for cls in (Event,Epoch,Anchored):
    for ends in itertools.product(*(range(i+1,5) for i in range(4))):
        for Z in itertools.product((0,3),repeat=4):
            for h,X in [(Q(2),[[0,1],[2,1],[0,0],[2,1]]),(Q(1,3),[[1,0],[1,1],[1,1],[0,1]])]:
                check(cls,X,Z,ends,h,3)
    rng=random.Random(2701)
    for h in (Q(1,32),Q(1),Q(5,2),Q(25)):
        for m in (Q(2),Q(33,16),Q(3)):
            for K in (2,5,9):
                X=[[Q(rng.randrange(8),7) for _ in range(K)] for i in range(10)]
                Z=[Q(rng.randrange(-2,8),3) for i in X]
                ends=[rng.randrange(i+1,11) for i in range(10)]
                check(cls,X,Z,ends,h,m)
    X=[[0,1],[2,1]]*4
    x,y=check(cls,X,[0]*8,[6,3,4,6,7,8,8,8],Q(2),3)
    u,v=check(cls,X,[3]+[0]*7,[7,3,4,6,7,8,8,8],Q(2),3)
    assert x[:6]==u[:6] and y[:6]==v[:6]
    if cls!=Event:
        short,z=check(cls,X[:5],[0]*5,[5,3,4,5,5],Q(2),3)
        assert x[:5]==short and y[:5]==z
        tot['truncation_pairs']+=1
    tot['hidden_pairs']+=1
with open(out/'square.csv','w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow('L T h exact_model_regret exact_model_drift gamma1 implemented_regret implemented_drift'.split())
    for l in (2,4,8,32,128,512,2048,8192):
        T=4*l*l;h=2*l;pairs=2*l-1;inc=1/(1+math.exp(-1/64))-.5
        regret=pairs*l*inc;drift=2*pairs*(l-1)*inc;gamma=math.sqrt(h+2*pairs*l*l)
        x=d=''
        if l<=8:
            X=[[0,0]]*h+[[0,1]]*(T-h);Z=[0]*h+[1-i//l%2 for i in range(T-h)]
            E=[[] for _ in X]
            for i,z in enumerate(Z):
                t=i+1 if i<h else l*(i//l+1)
                if t<T:E[t].append((i,z))
            x,d,*_=run('legacy',X,Z,E,h)
            assert abs(x-regret)+abs(d-drift)<1e-8
        writer.writerow([l,T,h,regret,drift,gamma,x,d])
tot.update({k:float('%.3g'%v) for k,v in mx.items()})
print(tot)
(out/'audit.json').write_text(json.dumps(tot,indent=2,sort_keys=True)+'\n')
