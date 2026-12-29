"""Independent small-game LPs. No imports from any implementation under test."""
import csv,itertools,math
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog

def game(ends,m,bin_id=None):
    T=len(ends)
    coords={};rows=[];cols=[];vals=[];b=[]
    def add(coeff,bound):
        for j,v in coeff:
            rows.append(len(b));cols.append(j);vals.append(v)
        b.append(bound)
    for y in itertools.product((-1,1),repeat=T):
        path=[]
        for i in range(T):
            hist=(i,tuple(y[j] for j in range(i) if ends[j]<=i))
            if hist not in coords:
                coords[hist]=len(coords)+1
                if bin_id is None:
                    add([(idx,1) for j,idx in enumerate(path) if ends[j]>i or y[j]<0]+[(coords[hist],1)],i+1)
            path.append(coords[hist])
        target=m*sum(y) if bin_id is None else sum(max(0,sum(y[j] for j in range(T) if bin_id[j]==l)) for l in set(bin_id))
        add([(0,-1)]+[(idx,-v) for idx,v in zip(path,y)],-target)
    A=coo_matrix((vals,(rows,cols)),shape=(len(b),len(coords)+1)).tocsr()
    c=[1]+[0]*len(coords)
    sol=linprog(c,A_ub=A,b_ub=b,bounds=[(None,None)]+[(0,m)]*len(coords),method='highs')
    assert sol.success and max(A@sol.x-b)<1e-7
    dual=sol.ineqlin.marginals
    assert max(dual)<=1e-7 and abs((A.T@dual)[0]-1)<1e-7
    lb=dual@b-m*np.maximum(0,(A.T@dual)[1:]).sum()
    assert abs(lb-sol.fun)<1e-7
    return sol.fun

def grid(n,s):
    if n==1:yield (s,);return
    for j in range(s+1):
        for rest in grid(n-1,s-j):yield (j,)+rest

def test_bins(ends,k,C):
    t=len(ends);b=6
    w=C[:,list(ends)]-C[:,:t]
    values=np.minimum(1,np.sqrt(w/b)).sum(axis=1)
    p=C[values.argmax()]
    labels=[];bound=0
    beta=1/math.sqrt(b)
    for i,r in enumerate(ends):
        q=[max(0,min((l+1)*b,p[r])-max(l*b,p[i])) for l in range(k)]
        labels.append(int(np.argmax(q)))
        d=max(q)
        if d:
            alpha=1/math.sqrt(d)
            bound+=.25*math.cos(beta)**(b-d)*(math.cos(alpha-beta)**d-math.cos(alpha+beta)**d)
    assert bound+1e-9>=max(values)/(8*math.sqrt(2))
    val=game(ends,1,labels)
    assert val+1e-8>=bound
    return [t,k,'.'.join(map(str,ends)),*[round(x,9) for x in (max(values),bound,val)]]
out=Path('results')
with open(out/'bins.csv','w') as f:
    wr=csv.writer(f,lineterminator='\n')
    wr.writerow('T k ends grid_value sign_bound LP'.split())
    for t in range(1,6):
        for k in (1,2):
            C=np.array([(0,)+tuple(itertools.accumulate(w)) for w in grid(t,6*k)])
            for ends in itertools.product(*(range(i+1,t+1) for i in range(t))):
                wr.writerow(test_bins(ends,k,C))
with open(out/'decoder_lp.csv','w') as f:
    wr=csv.writer(f,lineterminator='\n')
    wr.writerow('T m schedule linear_floor binary_LP'.split())
    for t in [2,4,6,8,10]:
        for m in (2,2.5,3):
            for label,ends in [('next',list(range(1,t+1))),('batch2',[min(t,2*(i//2+1)) for i in range(t)]),('hidden',[t]*t)]:
                val=game(ends,m)
                c=(math.sqrt(m)-math.sqrt(2))**2
                assert val>=t*c-1e-8 and val<=(m-1)*t+1e-8
                if label=='hidden':assert abs(val-(m-1)*t)<1e-7
                wr.writerow([t,m,label,round(t*c,9),round(val,9)])
