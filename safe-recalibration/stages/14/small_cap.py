"""Anytime policy for 1 <= m <= 2. Wrap the unconstrained interval learner.
The extra last expert is zero. All indices in releases are zero-based.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'13'))
from anytime import solve
import numpy as np
from math import sqrt

class SmallCap:
    def __init__(self,K,m):
        assert K>=2 and 1<=m<=2
        self.m=m
        self.n=0
        self.w=np.ones(K+1)/(K+1)
        self.k=(K+1).bit_length()-1
        self.R=np.zeros(K+1)
        self.pending={}
        self.cash=0.
        self.W=0.
        self.played=0
    def update(self,x,releases):
        self.n+=1
        s=self.n
        m=self.m
        assert len(x)==len(self.w)-1 and np.min(x)>=0 and np.max(x)<=m
        old=list(self.pending.values())
        for i,z in releases:
            anchor,q,a,X,used=self.pending.pop(i)
            self.cash-=a-max(0,abs(z-a)-abs(z))
            if used:self.R+=(abs(z)-abs(X-z))/m
        play=s-self.cash>=m
        before=self.cash
        anchors=[];widths=[]
        for i,(u,q,*_) in self.pending.items():
            if q<1:
                anchors.append(u)
                widths.append((u+1/len(u))*sqrt(1/(i+1)+q))
        w,gap,it=solve(self.w,self.R,np.zeros_like(self.w),sqrt(s/self.k)+self.W/self.k,
                  0.,1.,np.asarray(anchors),np.asarray(widths),1/sqrt(s))
        X=np.r_[x,0.]
        a=float(w@X) if play else 0.
        self.cash+=a
        assert self.cash<=s+1e-7
        if s>1:
            e=np.sum((w-self.w)**2/(w+self.w+2/len(w)))
            for v in old:
                q=v[1]
                if q<1:self.W+=min(1.,sqrt(q+e))-sqrt(q)
                v[1]+=e
        self.pending[s-1]=[w,0.,a,X,play]
        self.played+=int(play)
        self.w=w
        return a,play,before,gap,it
