"""Guarded compatibility layer for GD17. Use rational.BitPolicy for the bit theorem."""
import sys
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'17'))
from joint import Joint, Anytime

class Guarded:
    """Exact cash firewall for the physical outputs. The interior remains binary64."""
    def __init__(self,K,h,e,N=None):
        self.model=Joint(K,float(h),float(e),N) if N else Anytime(K,float(h),float(e))
        self.pending={};self.cash=Q(0);self.n=0;self.repairs=0
    def update(self,x,releases):
        clipped=[]
        for i,z in releases:
            z=min(Q(3),max(Q(0),Q(z)))
            a=self.pending.pop(i)
            self.cash-=min(a,2*z)
            clipped.append((i,float(z)))
        raw=Q(float(self.model.update([float(j) for j in x],clipped)))
        self.n+=1
        a=max(Q(0),min(self.n-self.cash,max(map(Q,x)),raw))
        if a!=raw:self.repairs+=1
        self.pending[self.n-1]=a;self.cash+=a
        assert 0<=self.cash<=self.n
        return a
