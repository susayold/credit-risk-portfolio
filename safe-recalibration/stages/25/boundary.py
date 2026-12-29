"""Gate discontinuity, fine-cell arithmetic, and original-unit replay."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import Counter
import sys,csv,importlib.util,json
import policy
def previous(n):
    s=importlib.util.spec_from_file_location('v'+str(n),Path(__file__).resolve().parents[1]/str(n)/'policy.py')
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
out=Path(sys.argv[1])
lib={22:previous(22),24:previous(24),25:policy}
counts=Counter()
# h=8 for the fixed large-regime case. Saving two credits suffices.
with open(out/'gate.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow('version t advice play action true_charged tracked'.split())
    for version,module in lib.items():
        model=module.BitPolicy(2,8,F(1,2),8)
        paid=0
        for i,x in enumerate([0,0,F(1501,1000),1,1,1,1,1]):
            a=model.update([x]*2,[(i-1,0)] if i else []);paid+=a
            assert paid<=model.cash<=i+1
            if i==3:assert model.live[i][4]==(version!=22)
            w.writerow([version,i+1,x,int(model.live[i][4]),a,paid,model.cash])
# Independent local exhaustive rounding tests, including close ties and both signs.
for P in (2,4,8,16,32):
    for r in range(-(2*P//3),2*P//3+1):
        for v in range(8*P+1):
            a=F(v,8*P);u=round(2*P*a)+r
            b=min([0,2],key=lambda j:abs(j*P-u))
            if 3*abs(b*P-u)>2*P:b=1
            nr=u-b*P
            assert 3*abs(nr)<=2*P and abs(a-F(b,2))<=1
            counts['carry_cells']+=1
            for j in range(5):
                t=F(j,4);hi=-(-t//1);lo=t//1;y=F(b,2)
                f=max(0,y-lo)
                assert max(0,y-t)<=f<=y
                assert abs(f-max(0,a-hi))<=2
                assert min(a,hi-a)-min(y,t-y)<=2
                counts['adaptive_checks']+=1
# GD24 thresholds on subcells with exact rational ties.
for S in (16,32,64):
    for i,j in product(range(-4,5),repeat=2):
        for den in (7,23,257):
            for tick in (1,2,S,2*S):
                a=F(tick,S)+F(i,den*S);t=F(tick,S)+F(j,den*S)
                y=F(a*S//1,S);hi=F(-(-t*S//1),S);lo=F(t*S//1,S)
                f=max(0,y-lo)
                assert max(0,y-t)<=f<=y and abs(f-max(0,a-hi))<=F(1,S)
                assert min(a,hi-a)-min(y,t-y)<=F(1,S)
                counts['floor_checks']+=1
                counts['wrong_fee']+=int(max(0,y-hi)<max(0,y-t))
# Each expert can reserve every proposed step on every path.
for delta,z,arrival in product((F(-1,1000),0,F(1,1000)),(F(0),F(1,7),F(3,4),F(1)),(1,2,12)):
    flags=[]
    for version,module in lib.items():
        q=module.BitPolicy(2,8,F(1,2),8);A=[];mask=[];cash=F(0)
        for i,x in enumerate([0,0,F(3,2)+delta,1,1,1,1,1]):
            if i>=arrival:
                y=A[i-arrival];cash+=max(0,abs(z-y)-abs(z))-y
            a=q.update([x,x],[(i-arrival,z)] if i>=arrival else [])
            cash+=a;A.append(a);mask.append(q.live[i][4])
            assert 0<=a<=x and cash<=q.cash<=i+1
            counts['replayed_decisions']+=1
        flags.append(mask)
    counts['streams']+=1;counts['gate_disagreements']+=int(flags[0]!=flags[1])
print(counts)
(out/'boundary.json').write_text(json.dumps(counts,sort_keys=True,indent=2)+'\n')
