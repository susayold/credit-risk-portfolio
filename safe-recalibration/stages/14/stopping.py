"""Exact stopped-walk witnesses and a rational enclosure of the analytic bound."""
from math import comb,isqrt
from fractions import Fraction as F
import csv,json,sys
from pathlib import Path
def fair(n):
    if n==0:return F(0)
    return F(n*comb(n-1,(n-1)//2),2**(n-1))
def phi(x):
    # 1 - sum_{j>=1} x^{2j}/((2j-1)2^j j!)
    q=x*x/2;v=F(1);p=F(1)
    for j in range(1,37):
        p*=q/j;v-=p/(2*j-1)
    return v-p*q/37/73/(1-q/38),v
def atan(q):
    a=sum((-1)**j*F(1,(2*j+1)*q**(2*j+1)) for j in range(30))
    return a,a+F(1,61*q**61)
def enclose():
    x=F(13069297277192,10**13);y=x+F(1,10**13)
    assert phi(x)[0]>0 and phi(y)[1]<0
    a,b=atan(5);c,d=atan(239)
    plo,phi_pi=16*a-4*d,16*b-4*c
    lo=F(1637993504228,10**12);hi=lo+F(1,10**12)
    assert lo**2<x*x*plo/2 and hi**2>y*y*phi_pi/2
    print('gamma and lower constant',float(x),float(y),float(lo),float(hi))
    return dict(gamma=[str(x),str(y)],lower_constant=[str(lo),str(hi)])
def walk(N,rate):
    # At time t stop if |S_t|^2 >= rate^2*t, or when t=N.
    # Integer denominators 2^(2N) for both sums.
    live={0:1};num=den=mass=0;central=1
    for t in range(1,N+1):
        if t%2:central=comb(t-1,(t-1)//2) if t==1 else central*2*(t-2)//((t-1)//2)
        ft=t*central if t%2 else t*(central*(t-1)//(t//2))
        # central is C(2j,j) at t=2j+1. At t=2j use C(2j-1,j-1).
        if t<=64:assert F(ft,1<<(t-1))==fair(t)
        a={}
        for x,w in live.items():
            for v in (x-1,x+1):a[v]=a.get(v,0)+w
        live={}
        for x,w in a.items():
            if t==N or x*x*rate.denominator**2>=rate.numerator**2*t:
                mass+=w<<(N-t)
                num+=(abs(x)*w)<<(2*N-t)
                den+=(ft*w)<<(2*N-2*t+1)
            else:live[x]=w
    assert mass==1<<N
    return F(num,den)
def main():
    out=enclose()
    rows=[]
    for n in (4,16,64,256,1024,4096):
        for c in (F(11,10),F(6,5),F(13,10)):
            q=walk(n,c)
            rows.append([n,str(c),int(q*10**9),float(q)])
        print(rows[-3:],flush=True)
    with open('results/stopping.csv','w') as f:
        w=csv.writer(f);w.writerow(['limit','boundary','floor_times_1e9','ratio']);w.writerows(rows)
    Path('results/enclosure.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
