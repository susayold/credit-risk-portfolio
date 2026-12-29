"""Exact next-round minimax via convex affine envelopes. No LP solver."""
from fractions import Fraction as F
from pathlib import Path
from csv import DictReader, writer
import sys

def hull(lines):
    # Maximum of lines on nonnegative cash. Equal-slope copies are redundant.
    by_slope = {}
    for s,c in lines:
        by_slope[s] = max(by_slope.get(s,c),c)
    pieces = []
    for s,c in sorted(by_slope.items()):
        while pieces:
            a,b,x0 = pieces[-1]
            x = (b-c)/(s-a)
            if x > x0:
                break
            pieces.pop()
        pieces.append((s,c,x if pieces else F(0)))
    return [(s,c) for s,c,_ in pieces]

def step(value,m):
    # w includes this issue's one credit, next w is w+1 or w+1-b.
    # For candidate value R the good branch needs b >= g(w)-R.
    # Each bad branch gives b <= (R+m-s*(w+1)-c)/(1-s).
    lines=[]
    for t,v in value:
        assert t<=0
        g=m+t+v
        lines.extend([(t-1,g),(t,g-m)])
        for s,c in value:
            lines.append((((1-s)*t+s)/(2-s),((1-s)*g+s+c-m)/(2-s)))
    return hull(lines)

def solve(out):
    # The previous CSV only enters AFTER computing all new values.
    rows=[]
    for m in map(F,('2','5/2','3')):
        f=[(F(0),F(0))]
        for n in range(1,11):
            f=step(f,m)
            v=max(s+c for s,c in f)
            assert 0<=v<=(m-1)*n
            rows.append((n,m,len(f),v,format(float(v),'.8f')))
        print(m,len(f),float(v),flush=True)
    previous={(int(x['T']),F(x['m'])):F(x['binary']) for x in
              DictReader(Path('../20/results/repair_values.csv').open())
              if x['ends']=='.'.join(map(str,range(1,int(x['T'])+1)))}
    assert len(previous)==15
    assert all(previous[n,m]==v for n,m,_,v,_ in rows if n<=5)
    with (out/'bellman.csv').open('w') as fp:
        w=writer(fp,lineterminator='\n')
        w.writerow(['T','m','pieces','exact','decimal'])
        w.writerows(rows)

if __name__=='__main__':solve(Path(sys.argv[1]))
