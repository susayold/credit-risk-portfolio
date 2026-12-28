"""Causal correction. Neither future release dates nor current labels enter this class."""
import numpy as np
class Correction:
    def __init__(self,dim):
        self.known=np.zeros(dim);self.v=np.zeros(dim)
        self.live={};self.defects=[];self.V=[];self.widths=[]
    def settle(self,i,error):
        _,_,b=self.live.pop(i)
        assert np.all(abs(error)<=b+1e-7)
        self.known+=error
    def choose(self,i,width):
        # state of previously issued, unresolved labels, before increment to this v
        if self.live:
            a,q,b=map(np.stack,zip(*self.live.values()))
            def fn(v):
                u=v-a
                return v-self.known-(b*u/np.sqrt(q+(v-self.v)**2+u*u)).sum(0)
            r=b.sum(0)
            lo=self.known-r;hi=self.known+r
            # Bisection brackets a zero by continuity, not monotonicity.
            for _ in range(54):
                mid=(lo+hi)/2;val=fn(mid)
                lo=np.where(val<0,mid,lo);hi=np.where(val>0,mid,hi)
            v=(lo+hi)/2
            defect=np.linalg.norm(fn(v))
            delta=(v-self.v)**2
            for entry in self.live.values():entry[1]+=delta
        else:v=self.known.copy();defect=0.
        assert defect<1e-6
        self.live[i]=[v.copy(),np.ones_like(v),width.copy()]
        self.v=v
        self.defects.append(defect);self.V.append(v);self.widths.append(width)
        return v
    def audit(self,errors,d,check_all=False):
        """A posteriori pathwise certificate. No call to choose or settle."""
        V=np.array(self.V);b=np.array(self.widths);n=len(V)
        assert abs(V[0]).max()<1e-9
        assert (errors*V).sum(1).max()<1e-6
        S=errors.cumsum(0);eta=np.linalg.norm(self.defects)
        assert (abs(errors)<=b+1e-7).all()
        for t in (range(1,n+1) if check_all else [n]):
            path=np.vstack([V[:t],S[t-1]])
            du=np.diff(path,axis=0)
            Q=np.vstack([np.zeros(V.shape[1]),(du*du).cumsum(0)])
            ii=np.arange(t);tau=np.minimum(ii+d[:t],t)
            inc=(np.sqrt(np.maximum(0,Q[tau]-Q[ii]))*b[:t]).sum()
            lhs=(S[t-1]@S[t-1]+Q[-1].sum())/2
            rhs=b[:t].sum()+3*inc+eta*np.sqrt(Q[-1].sum())
            assert lhs<=rhs+1e-5
        return dict(defect=eta,norm_peak=np.linalg.norm(S,axis=1).max(),last_lhs=lhs,last_rhs=rhs)
