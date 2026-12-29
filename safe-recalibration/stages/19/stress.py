"""Compare every state and check boundaries outside the speed suite."""
import sys,csv,json,itertools,random
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'18'))
import fast,rational
from probe import stream
rng=random.Random(1919)
out=Path('results')
stats=Counter()
def width(v):
    if isinstance(v,(tuple,list,dict)):
        return max((width(x) for x in (v.values() if isinstance(v,dict) else v)),default=0)
    if isinstance(v,(F,int)):return max(v.numerator.bit_length(),v.denominator.bit_length())
    return 0
def compare(T,K,e,h,mode,den=0,anytime=False,source=None):
    args=(K,h,e)
    A,B=[mod.BitAnytime(*args) if anytime else mod.BitPolicy(*args,T) for mod in [rational,fast]]
    ends=[];z=[];acts=[];X=[]
    maxout=maxstate=maxadvice=0
    for t in range(T):
        ev=[(i,z[i]) for i in range(t) if ends[i]==t]
        rng.shuffle(ev)
        def fee(a,y):return max(0,abs(a-y)-abs(y))
        balances=[F(0)]*K
        for i in range(t):
            balances=[min(h,c+1-(a if ends[i]>t else fee(a,z[i]))) for c,a in zip(balances,X[i])]
        if source:
            x,y=source[t];x=list(map(F,x));y=F(y)
        else:
            x=[]
            for j,c in enumerate(balances):
                cap=min(2+e,1+c)
                if den:
                    # Fresh odd denominators. The charge order is reversed inside some batches.
                    q=rng.getrandbits(den)|(1<<(den-1))|1
                    x.append(min(cap,F(rng.randrange(q//4,q),q)))
                else:x.append(cap*F(rng.choice([0,1,2,3,3,3]),3))
            y=rng.choice([F(3),F(-2**220),F(2**220),min(x)/2,F(1,7),F(0)])
        assert all(0<=a<=min(2+e,1+c) for a,c in zip(x,balances))
        r=[t+1,T,4*(t//4+1),t+1+int(y>0)*rng.randint(0,5)][mode]
        ends.append(r);X.append(x);z.append(y)
        u=A.update(x,ev);v=B.update(x,list(reversed(ev)))
        assert u==v and 0<=u<=max(x)
        acts.append(v)
        cost=sum(a if ends[i]>t else fee(a,z[i]) for i,a in enumerate(acts))
        assert cost<=t+1
        a,b=A,B
        if anytime:
            assert (A.R,A.start,A.iterations,A.ends)==(B.R,B.start,B.iterations,B.ends)
            a,b=A.model,B.model
        else:assert cost==a.cash
        assert vars(a)=={k:v for k,v in vars(b).items() if k!='snap'}
        maxstate=max(maxstate,width(vars(b)));maxout=max(maxout,width(v));maxadvice=max(maxadvice,width(x))
        stats['anytime' if anytime else a.kind]+=1
        stats['batches']+=int(len(ev)>1)
        stats['price_positive']+=int(b.p>0)
        stats['transfers']+=b.steps
        stats['saturated']+=sum(v[-2]>=1 for v in a.live.values())
        a.steps=b.steps=0
    return [T,K,den,maxadvice,maxout,maxstate]
for e,h,mode in itertools.product([F(0),F(1),F(1,2**80),F(2,3)],[0,1,2,3,4,5],range(4)):
    T=9
    h=[F(0),e*T/2,e*T/2+F(1,2**100),e*T-F(1,2**100),e*T,F(2**300)][h]
    if h>=0:compare(T,4,e,h,mode)
for m in range(4):
    compare(15,4,F(2,3),F(3),m,anytime=True)
    compare(3,19,F(1),F(1),m)
compare(51,2,F(0),F(51),0,source=stream(6,3,12))
for e in [F(0),F(1)]:compare(46,2,e,F(9),1)
original_exp=rational.expo
if "--quick" in sys.argv:rational.expo=fast.expo  # Only for the wide input sweep
with open(out/'widths.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('T K generator_bits advice_bits action_bits stored_bits'.split())
    for T in [8,16,32]:
        for den in [8,24,56,112]:
            w.writerow(compare(T,4,F(1,2),F(3*T,8),2,den))
rational.expo=original_exp
for t in range(1,7):
    for ends in itertools.product(*(range(i+1,t+1) for i in range(t))):
        for k in (1,2):
            assert fast.certificate(ends,k)==rational.certificate(ends,k)
            stats['certificate_pairs']+=1
for j in range(144):
    M=1<<rng.randrange(12,75);n=rng.randrange(1,25)
    x=rng.choice([F(0),F(1,2**200),F(rng.randint(0,3*n*71),71),F(3*n)])
    assert fast.expo(x,n,M)==rational.expo(x,n,M)
    stats['exp_pairs']+=1
print(stats)
(out/'stress.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
