"""Direct history specification for GD12 and GD13, independent of both solvers.
No imports from the project. Replay all past fees and solve by SLSQP.
"""
from math import sqrt,ceil
import numpy as np
from scipy.optimize import minimize

class Reference:
    def __init__(self,K,m,h,horizon=None,local=True):
        self.local=local and horizon is None
        self.K,self.m,self.h=K,m,h
        self.horizon=horizon
        self.history=[]
        self.labels={}
        self.issued=[]
        self.weights=[]
        self.accounts=[]
        self.flags=[]
        self.on=False

    def prepare(self,x,arrivals):
        self.history.append(np.array(x))
        t=len(self.history)
        N=self.horizon or t
        k=self.K.bit_length()-1
        m=self.m
        b=min(self.h,N)
        for i,z in arrivals:
            assert i<t-1 and i not in self.labels
            self.labels[i]=(z,t)
        bal=np.zeros(self.K);score=bal.copy()
        charge=0;pending=[]
        for i,u in enumerate(self.history):
            if i in self.labels:
                z=self.labels[i][0]
                fee=np.maximum(0,u-2*max(z,0))
                score+=np.minimum(u,2*max(z,0)-u)
                charge+=max(self.issued[i]-2*max(z,0),0)
            else:
                fee=u
                if i<t-1:
                    charge+=self.issued[i]
                    pending.append(i)
            played=self.flags[i] if i<len(self.flags) else self.on
            if self.local and not played:bal=np.full(self.K,min(i+1,b),dtype=float)
            else:bal=np.minimum(b,bal+1-fee)
            assert min(bal)>=-1e-6
        self.accounts.append(bal)
        self.flags.append(int(self.on))
        idle=0
        for p in reversed(self.flags):
            if p:break
            idle+=1
        reserve=charge+m*self.on
        future=(t>=ceil(2*m) and (t==ceil(2*m) or (t+1-reserve>=m and
                (idle==0 or idle>=2*(b+(0 if self.local else m*(len(pending)+1)))))))
        if t==self.horizon:future=False
        self.future=future
        self.charge=charge
        if t>2:
            W=np.stack(self.weights)
            moves=np.diff(W,axis=0)
            e=np.sum(moves**2/(W[1:]+W[:-1]+2/self.K),axis=1)
            balances=np.stack(self.accounts[:-2])
            increments=np.sum(balances*moves,axis=1)*np.array(self.flags[1:-1])
            path=np.r_[0.,increments.cumsum()]
        else:
            path=np.array([0.]);e=np.array([])
        total=0;parts=[]
        for i in range(t-1):
            end=self.labels[i][1]-1 if i in self.labels else len(e)
            q=e[i:end].sum()
            total+=min(1,sqrt(q))
            if i not in self.labels and q<1:
                v=self.weights[i]
                radius=sqrt(q+1/(self.horizon or (i+1)))
                parts.append((v,radius*(v+1/self.K)))
        B=min(b*sqrt(k),sqrt(b*N))
        factor=1 if B==0 else max(0,1-(max(path)-path[-1])/B)
        score+=2*m*factor*future*bal
        theta=sqrt(N/k)+total/k
        penalty=0
        if b*k<=N:theta+=12*m*b/sqrt(k)
        else:penalty=3*m/B
        def eval_obj(w):
            y=w+1/self.K
            value=score@w-theta*y@np.log(y)-penalty*(w@bal)**2
            grad=score-theta*(np.log(y)+1)-2*penalty*(w@bal)*bal
            for v,width in parts:
                z=w-v
                den=abs(z)+width
                value+=(m+2*m*m)*np.sum(z*z/den)
                grad+=(m+2*m*m)*z*(abs(z)+2*width)/den**2
            return value,grad
        self.eval=eval_obj
        self.tol=1/sqrt(N)
        self.theta=theta

    def gap(self,w):
        _,g=self.eval(w)
        return g.max()-g@w

    def select(self):
        w=self.weights[-1] if self.weights else np.full(self.K,1/self.K)
        def objective(x):
            f,g=self.eval(x)
            return -f/self.theta,-g/self.theta
        sol=minimize(objective,w,method='SLSQP',jac=True,
                 bounds=[(0.,1.)]*self.K,constraints=[dict(type='eq',
                  fun=lambda x:x.sum()-1,jac=lambda x:np.ones_like(x))],
                 options={'ftol':1e-12,'maxiter':400})
        v=sol.x.clip(0,1)
        v=v/v.sum()
        assert self.gap(v)<=self.tol+1e-7,(sol.message,self.gap(v))
        return v

    def commit(self,w):
        gap=self.gap(w)
        assert gap<=self.tol+1e-6,(gap,self.tol,len(self.flags))
        a=float(w@self.history[-1]) if self.on else 0.
        assert self.charge+a<=len(self.history)+1e-6
        self.weights.append(w.copy());self.issued.append(a)
        self.on=self.future
        return a,gap
