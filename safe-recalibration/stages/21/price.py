"""Additional GD21 check of the Zinkevich specialization. No delay beyond one."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import sys,csv
def check(m):
    rows=0;max_loss=Q(0)
    for outcomes in product((0,1),repeat=9):
        cash=p=S=peak=weighted=squares=loss=Q(0)
        skips=0
        for x in outcomes:
            cash+=1
            if cash<m:
                skips+=1
                y=Q(0)
                loss+=(1-2*x)*m
            else:
                b=2*m/(2+p)
                assert 0<=b<=cash
                cash-=x*b
                y=x*b-1
                diff=(1-2*x)*(m-b)
                stage=diff+p*y
                t=2+p
                assert stage==m+2-t-2*m/t
                assert m+2-stage>=0 and (m+2-stage)**2>=8*m # <= c_m
                loss+=diff
            S+=y; peak=max(peak,S)
            weighted+=p*y; squares+=y*y
            p=max(Q(0),min(m,p+y/3))
        assert m*peak-weighted<=(9*m*m+squares/3)/2
        assert peak>=skips-m
        max_loss=max(max_loss,loss)
        rows+=1
    return m,9,rows,format(float(max_loss),'.8f')
with (Path(sys.argv[1])/'price.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['m','T','paths','worst_OGD_cost_decimal'])
    for m in (Q(2),Q(5,2),Q(3)):w.writerow(check(m))
