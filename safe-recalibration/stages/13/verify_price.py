"""Integer/fraction audit of lower certificates, independent of a floating-point LP."""
from collections import defaultdict
from hunt import lower,check,F,gzip,json
from independent import check as expand
def direct(doc):
    n=doc['n']
    ds=doc['schedules']
    vals=[expand(n,x,[d],[F(1)]) for x,d in zip(doc['known'],ds)]
    counts=defaultdict(F);cost=F(0);normalizer=F(0)
    for row,u in doc['common']['dual'].items():
        weight=F(u)
        assert weight>=0
        j,tail=divmod(int(row),1<<(n-1))
        bits=[1]+list(map(int,format(tail,'0%db'%(n-1))))
        for flip in [0,1]:
            y=[v^flip for v in bits]
            # Raw absolute loss at prediction zero, less best bit loss.
            cost+=weight*(sum(y)-min(sum(y),n-sum(y)))
            normalizer+=weight*vals[j]
            seen=[]
            for t in range(n):
                for i in range(t):
                    if i+ds[j][i]==t:seen.append((t,i,y[i]))
                counts[t,tuple(seen)]+=weight*(1-2*y[t])
    return (cost+sum(min(0,v) for v in counts.values()))/normalizer
def verify():
    eight=json.loads(gzip.open('../12/results/subset8.json.gz').read())
    assert direct(eight)==check(eight)==lower(eight)==F(21848,18311)
    print('eight OK')
    doc=json.loads(gzip.open('results/ten.json.gz').read())
    r=lower(doc)
    assert r==direct(doc) and r>F(21848,18311)
    print('ten',len(doc['schedules']),len(doc['common']['dual']),float(r),r)
    with open('results/price.txt','w') as f:
        print('schedules',len(doc['schedules']),'dual rows',len(doc['common']['dual']),file=f)
        print('exact lower witness',r,file=f)
        print('rounded down to six decimal places',F(int(10**6*r),10**6),file=f)
        for d,u in zip(doc['schedules'],doc['known']):print(','.join(map(str,d)),u['price'],file=f)
if __name__=='__main__':verify()
