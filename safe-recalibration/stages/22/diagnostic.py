"""Additional finite illustration for Proposition 17. Floating-point only.
The analytic certificate in surplus.py is independent of this diagnostic."""
import math,csv,sys
from random import Random
from pathlib import Path
from statistics import mean
def run(seed,n=10000,h=200):
    rng=Random(seed)
    q=1/math.sqrt(6);rho=4*h/(4*h+3);eta=math.sqrt(8*math.log(5)/n)/6
    prof=[0]*5
    mixture=cash=A=0.
    for t in range(n):
        j=t%3
        total=max(prof)
        w=[math.exp(eta*(v-total)) for v in prof]
        u=3*(w[j]+w[4])/sum(w) if t>=2 else 0.
        cash+=1
        b=min(rho*u,cash)
        sign=-1 if rng.random()<q else 1
        if sign<0:cash-=b
        assert cash>=0
        mixture+=sign*u;A+=sign*b
        if t>=2:
            prof[j]+=sign*3;prof[4]+=sign*3
    G=max(prof[:4]);L=int(max(mixture-G,0))
    eta2=math.sqrt(8*math.log(2)/(3*n))/6
    # Tail outcomes one, two remaining distinct actions. Both decoders
    # coincide except that the second may take a unit action during the wait.
    tail=sum(1/(1+math.exp(-eta2*i)) for i in range(3*n-L))
    reg=G+3*n-A-rho*tail
    enc=(G+3*n+12*n-rho*(mixture+tail+12*n))/6
    assert enc<=math.sqrt(n*math.log(5)/2)+math.sqrt(3*n*math.log(2)/2)+4*n*(1-rho)+1e-7
    return seed,L,enc,reg,reg-L
rows=[run(i) for i in range(22000,22032)]
with (Path(sys.argv[1])/'diagnostic.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(('seed','wait','encoded_regret','greedy_regret','override_wait_regret'))
    for a,b,*v in rows:w.writerow([a,b]+[format(x,'.6f') for x in v])
print([mean(t) for t in zip(*rows)])
