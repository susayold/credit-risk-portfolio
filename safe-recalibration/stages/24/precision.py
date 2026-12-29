"""Use exact, mutually awkward input denominators. Inspect named state,
including sampled Python local variables, not memory of the whole interpreter."""
from pathlib import Path
import sys,csv,math,random
from fractions import Fraction as F

import policy
def width(v):
    if isinstance(v,int):return v.bit_length()
    if isinstance(v,F):return max(v.numerator.bit_length(),v.denominator.bit_length())
    if type(v) in (list,tuple):return max(map(width,v),default=0)
    return 0
def run(N,K,L,mode):
    rand=random.Random(2341+N+K+L)
    e=F(2,3)
    h={'small':F(1,7),'middle':N*F(5,11),'large':F(N),'anytime':N*F(5,11)}[mode]
    def scalar():
        b=rand.randrange(2**(L-2),2**(L-1))|1
        return F(rand.randrange(1,b),b)
    X=[[scalar() for _ in range(K)] for _ in range(N)]
    Z=[scalar() if t%3!=0 else -scalar() for t in range(N)]
    events=[[] for _ in range(N)]
    for i,v in enumerate(Z):
        s=i+1+rand.randrange(4)
        if s<N:events[s].append((i,v))
    den=math.lcm(*[a.denominator for a in [h,e]+Z+sum(X,[])])
    model=policy.BitAnytime(K,h,e) if mode=='anytime' else policy.BitPolicy(K,h,e,N)
    sizes=[0]*7;outputs=[];snap=[0]
    def probe(frame,kind,arg):
        if frame.f_code.co_filename==policy.__file__ and kind=='return':
            for k,v in frame.f_locals.items():
                if k in ('sum_n','sum_d','den','num','g','P','D','A','B','U','V','H'):
                    snap[0]=max(snap[0],width(v))
        return probe
    # Trace only sizes <=32, recording locals at function return.
    if N<=32:sys.setprofile(probe)
    try:
        for t in range(N):
            y=model.update(X[t],events[t]);outputs.append(y)
            m=model.model if mode=='anytime' else model
            assert y>=0 and y<=max(X[t]) and m.cash<=m.n
            den0=m.S*h.denominator
            assert m.S%y.denominator==0 and m.S%m.cash.denominator==0
            assert (m.M*m.m.denominator)%m.dual.denominator==0
            assert all(den0%v.denominator==0 for v in m.C)
            assert all((den0*m.M)%v.denominator==0 for v in (m.Y,m.J))
            assert all(m.M%v.denominator==0 for v in m.w)
            if m.kind=='middle':
                # Inspect both pre-issue prices retained by the model.
                B=m.B
                assert B.denominator==1
                assert 0<=m.info[0]<=1 and 0<=m.info[1]<=F(1,6)
            sizes=[max(u,width(v)) for u,v in zip(sizes,(y,m.cash,m.dual,m.info[:2],m.Y,m.J,m.C))]
    finally:sys.setprofile(None)
    cash=F(0)
    for t,row in enumerate(events):
        for i,z in row:cash+=max(0,abs(z-outputs[i])-abs(z))-outputs[i]
        cash+=outputs[t]
        assert cash<=t+1
    return [N,K,L,mode,den.bit_length(),*sizes,snap[0] if N<=32 else '']
if __name__=='__main__':
    with (Path(sys.argv[1])/'widths.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T K input_bits mode common_den_bits action cash dual price Y J balances return_local_sample'.split())
        for N,K in ((12,4),(24,5),(32,4),(48,4)):
            for L in (12,31,61):
                for mode in ('small','middle','large','anytime'):
                    if mode=='anytime' and N>24:continue
                    row=run(N,K,L,mode);w.writerow(row);f.flush()
    old=list(csv.DictReader(open(Path(__file__).resolve().parents[1]/'23/results/widths.csv')))
    new=list(csv.DictReader(open(Path(sys.argv[1])/'widths.csv')))
    assert len(new)==len(old)==42
    for r,z in zip(old,new):
        assert all(r[k]==z[k] for k in ('T','K','input_bits','mode','common_den_bits'))
        assert int(z['action'])<int(r['action'])
    print('denominator invariants passed')
