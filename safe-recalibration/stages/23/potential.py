"""Independent polynomial and exact event tests for section 8.3."""
import sys,json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
C=Counter()
def phi(B,Y,J,z):
    return J+B*B/(B+J-Y)+z*B*B/(B+J-Y)**2
def check(B,h,Y,J,z,d,extra):
    x=1+(J-Y)/B
    alpha=2*z/(B*x**3)
    if z-d+extra<0:return
    assert d<=0 or extra==0
    assert B*x>d
    step=phi(B,Y+d,J,z-d)-phi(B,Y,J,z)-alpha*d
    poly=(B*x)**2-3*B*x*z+2*d*z
    assert step*B*x**3*(B*x-d)**2==-d*d*poly
    C['identities']+=1
    if B>=12*max(1,h):assert poly>=0
    if poly<0:C['uncapped_failures_at_reduced_scale']+=1
    z1=min(h,z-d+extra)
    change=phi(B,Y+d,max(J,Y+d),z1)-phi(B,Y,J,z)-alpha*d-extra
    assert change<=0,(B,h,z,d,change)
    C['capped_events']+=1
    if Y+d>J:C['record_crossings']+=1
    if extra:C['defect_events']+=1
for h in map(F,('1/8','1/2','1','7/5','3','5','12','99/7')):
    for a in (3,12):
        B=a*max(F(1),h)
        for j in range(13):
            z=h*j/12
            for r in (F(0),F(1,1024),F(1,2),F(1),F(10)):
                for k in range(-12,9):
                    d=F(k,4)
                    for extra in ((F(0),F(1,3),F(3)) if d<0 else (F(0),)):
                        check(B,h,-r*B,F(0),z,d,extra)
# Strictly below 3h, counterexample to the LOCAL inequality. No record reset.
B,h,z,J,Y,d=map(F,('5/2','1','1','0','-1/16','1/32'))
x=1+(J-Y)/B
gap=phi(B,Y+d,J,z-d)-phi(B,Y,J,z)-d*2*z/(B*x**3)
assert gap>0
C['bad_scale_witness_gap']=str(gap)
(Path(sys.argv[1])/'potential.json').write_text(json.dumps(C,indent=2,sort_keys=True)+'\n')
print(C)
