import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'17'))
from joint import Joint
def stream(b,c,r):
    z=-float(2**60)
    return [([0,0],0.)]*b+[([2,0],2.)]*c+[([2,1],z)]*(b+c)+[([0,2],2.)]*r+[([1,2],z)]*(b+c+r)
def replay(inputs,A):
    balances=[0.,0.];actual=0;log=[]
    for t,(x,z) in enumerate(inputs):
        a=A.update(x,[(t-1,inputs[t-1][1])] if t else [])
        fees=[0 if z>0 else v for v in x]
        balances=[1+b-f for b,f in zip(balances,fees)]
        assert min(balances)>=0
        actual+=a if z<=0 else 0.
        log.append((t,z,*x,a,actual,A.cash))
    return log
if __name__=='__main__':
 for b in [6,12,24,48,96]:
    for c in [3,6,9,12]:
        for r in [12,24,32]:
            inputs=stream(b,c,r)
            log=replay(inputs,Joint(2,len(inputs),0.,len(inputs)))
            if log[-1][-2]>len(inputs)+.01:
                print(b,c,r,len(inputs),log[-1]);break
