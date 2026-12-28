"""Exploratory search for block lengths improving a fixed dual witness.
A real-valued suggestion here is not a certificate. Recheck by fractions.
"""
from prices import *
from scipy.optimize import linprog
import numpy as np
def explore(n):
    doc=json.loads(gzip.decompress(Path('results/price%d.json.gz'%n).read_bytes()))
    ds=schedules(n);u={int(i):float(F(x)) for i,x in doc['hidden']['dual'].items()}
    g=np.zeros(n);c={};U={}
    block=2**(n-1)
    for row,w in u.items():
        r,s=divmod(row,block);d=ds[r];U[d]=U.get(d,0)+w
        y=np.array([1]+[1 if x=='1' else -1 for x in format(s,'0%db'%(n-1))])
        g+=w*y*np.sign(y.sum())
        for t in range(1,n):
            seen=[i for i in range(t) if i+d[i]<=t]
            if not seen:continue
            key=t,tuple((i,d[i],y[seen[0]]*y[i]) for i in seen)
            c[key]=c.get(key,0)+w*y[seen[0]]*y[t]
    for (t,key),v in c.items():g[t]-=abs(v)
    # optimize a fixed linear minorant of the numerator on the positive cone
    from scipy.sparse import coo_matrix
    I=[];J=[];V=[];b=[]
    def add(coeff,rhs=0):
        for j,x in coeff.items():I.append(len(b));J.append(j);V.append(x)
        b.append(rhs)
    add({n+i:2*p for i,p in enumerate(U.values())},1.)
    offset=n+len(U)
    for i,d in enumerate(U):
        H={}
        for tail in product((-1,1),repeat=n-1):
            y=(1,)+tail
            a={n+i:-2}
            for t in range(1,n):
                seen=[k for k in range(t) if k+d[k]<=t]
                if not seen:continue
                key=t,tuple((k,d[k],y[seen[0]]*y[k]) for k in seen)
                j=H.setdefault(key,len(H)+offset)
                a[j]=-y[seen[0]]*y[t]
            for sign in [-1,1]:add({**a,**{t:sign*v for t,v in enumerate(y)}})
        for (t,key),j in H.items():add({t:-1,j:1});add({t:-1,j:-1})
        offset+=len(H)
    A=coo_matrix((V,(I,J)),shape=(len(b),offset))
    res=linprog(np.r_[-g,np.zeros(offset-n)],A_ub=A,b_ub=b,bounds=[(0,None)]*(n+len(U))+[(None,None)]*(offset-n-len(U)),method='highs')
    print(n,-res.fun,res.x[:n])
if __name__=='__main__':
    for i in range(4,8):explore(i)
