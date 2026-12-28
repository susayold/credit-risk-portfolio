"""Check prefix inequalities on replayed and adversarial account paths."""
import numpy as np
from evaluate import events,make,prev,write,pd,Stream
import anytime

def audit(E,z,d,m,h,forced=False):
    T,K=E.shape;k=K.bit_length()-1
    C=[];w=[];nxt=[];a=[];slope=[];P=[]
    p=Stream(K,m,h)
    saved=anytime.solve
    idx=np.arange(T);r=idx+d
    spent=0
    try:
        for t,(x,arrivals) in enumerate(zip(E,events(z,d))):
            if forced:anytime.solve=lambda *args:(np.eye(K)[t%K],0.,0)
            u,row=p.update(x,arrivals)
            a.append(u);P.append(row['play'])
            nxt.append(row['next']);slope.append(row['lag'])
            w.append(p.w);C.append(p.C)
            realized=np.maximum(0,np.array(a)-2*np.maximum(z[:t+1],0))
            cost=np.where(r[:t+1]<=t,realized,a).sum()
            assert abs(cost-p.spent)<1e-6 and cost<=t+1+1e-6
            spent=max(spent,cost/(t+1))
    finally:anytime.solve=saved
    C=np.array(C);w=np.array(w);nxt=np.array(nxt);slope=np.array(slope)
    V=np.max(abs(np.diff(np.vstack([np.zeros(K),C]),axis=0)),axis=1)
    assert np.all(V.cumsum()<=(3+2*m)*(idx+1)+1e-7)
    b=np.minimum(h,idx+1);B=np.minimum(b*np.sqrt(k),np.sqrt(b*(idx+1)))
    G=abs(z[:,None])-abs(z[:,None]-E)
    assert h>0
    slack=[]
    for n in range(1,T+1):
        # The terminal direction is changed only in this proof audit.
        u=np.eye(K)[np.argmax(G[:n].sum(0))]
        W=np.vstack([w[:n],u]);delta=np.diff(W,axis=0)
        x=(delta*C[:n]).sum(1);y=nxt[:n]*x
        J=max(0,y.cumsum().max())
        Z=(w[:n]*C[:n]).sum(1)
        rec=B[n-1]/2+slope[:n]@y+1.5*(y*y/B[:n]).sum()-J
        assert rec>=-1e-6
        j=int(np.sum(b[:n]*k>idx[:n]+1))
        if j:
            inv=1/B[:j]
            lhs=inv@(y[:j]**2+2*Z[:j]*x[:j])
            rhs=inv[-1]*b[j-1]**2-np.diff(inv)@(b[:j-1]**2)+2*inv[:-1]@(b[1:j]*V[1:j])
            assert lhs<=rhs+1e-6
        diff=abs(W[np.minimum(n,r[:n])]-w[:n]).sum(1)
        begin=0;excess=0
        for i in range(n):
            if not P[i]:continue
            if i==0 or not P[i-1]:begin=i;excess=0.
            excess+=max(0,a[i]-2*max(z[i],0))-1
            if i==n-1 or not P[i+1]:
                bound=b[begin-1]+y[begin-1:i].sum()+m*diff[begin:i+1].sum()
                assert excess<=bound+1e-6
        slack.append(rec)
    return dict(T=T,K=K,min_record_slack=min(slack),peak=spent,starts=sum(np.diff(P)==1),idle=T-sum(P))
def main():
    out=[]
    for name,g in pd.read_csv('../10/data/panels.csv').groupby('panel'):
        start=90 if name=='CFPB' else 96
        base,prop=make(g.y.values,g.d.values,start)
        x=g.iloc[start:];d=x.d.values;y=x.y.values
        z=(y-base)*np.where(prop>=base,1.,-1.)
        E=prev.experts(np.minimum(abs(prop-base),25),z,d,12)
        out.append(dict(case=name,**audit(E,z,d,13,12)))
    for K in (2,4,8):
        for h in (K-1,2*K,31):
            for d in (1,11,500):
                T=200
                E=K*np.eye(K)[np.arange(T)%K];E[:K]=0
                out.append(dict(case=f'forced_{K}_{h}_{d}',**audit(E,np.zeros(T),np.full(T,d),K,h,True)))
    df=write(out,'pathwise')
    print('prefixes',df['T'].sum(),df.peak.max())
if __name__=='__main__':main()
