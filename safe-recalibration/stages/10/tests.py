"""Hidden-schedule LP, pathwise checks and causal perturbations. Seeded."""
from run import make
from controller import *
from geometry import geometry
from test_limits import exact
from itertools import product
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def save(name,rows):pd.DataFrame(rows).to_csv('results/'+name+'.csv',index=False)
def lp(T):
    # One action variable per visible history shared by all consistent schedules.
    # Price normalized by exact optimal value with known schedule (binary game).
    Y=np.array(list(product((0,1),repeat=T)))
    R=[];C=[];V=[];rhs=[];prices=[];hist={};ref=[]
    for d in product(*(range(1,T-i+1) for i in range(T))):
        v=exact(d);ref.append(v)
        for y in Y:
            i=len(rhs)
            for t in range(T):
                h=tuple((j+d[j],int(y[j])) if j+d[j]<=t else None for j in range(t))
                R.append(i);C.append(hist.setdefault(h,len(hist)));V.append(1-2*y[t])
            rhs.append(min(0,T-2*y.sum()));prices.append(v)
    L=len(rhs);k=len(hist)
    A=coo_matrix((V+list(-np.asarray(prices)),(R+list(range(L)),C+[k]*L)),shape=(L,k+1))
    res=linprog(np.r_[np.zeros(k),1],A_ub=A,b_ub=rhs,bounds=[(0,1)]*k+[(0,None)],method='highs')
    assert res.success and res.fun>=1-1e-7
    dual=-res.ineqlin.marginals
    # Dual lower bound after minimizing over action boxes.
    u=dual/(dual@prices)
    lb=-u@rhs+np.minimum(0,(A.T@u)[:-1]).sum()
    assert abs(lb-res.fun)<1e-6
    return dict(T=T,schedules=len(ref),paths=L,variables=k,ratio=res.fun,dual_lower=lb)
def perturb():
    rows=[];rng=np.random.default_rng(4901)
    for i in range(48):
        T=42;h=[0,1,4,12][i%4]
        d=rng.choice([1,2,8,65],T)
        z=rng.uniform(-10,18,T);D=rng.uniform(0,24,T)
        E=prev.experts(D,z,d,h)
        a,r,_=run_control(E,z,d,h,13,True)
        t=rng.integers(2,T-1);hidden=(np.arange(T)+d>t)
        zz=z.copy();dd=d.copy();zz[hidden]=-zz[hidden];dd[hidden]=T+2
        aa,_,_=run_control(prev.experts(D,zz,dd,h),zz,dd,h,13,True)
        np.testing.assert_allclose(a[:t+1],aa[:t+1],atol=1e-10,rtol=0)
        rows.append(dict(kind='random',run=i,cut=t,h=h,**r))
    for h in [1,4,12]:
        T=240;E=np.tile(np.array([[1,0]]*h+[[1,h+1]],float),(T//(h+1)+1,1))[:T]
        for name,j in [('sparse',np.arange(T)%20==0),('burst',np.arange(T)<12)]:
            d=np.where(j,180,13)
            for good in (0,1):
                z=13.*j*good
                for e in E.T:prev.check(e,z,d,h)
                a,r,tr=run_control(E,z,d,h,h+1,True)
                assert r['triggers'] and r['complete']>0
                for t in range(T):
                    idx=np.arange(t);fees=np.where(idx+d[:t]<=t,prev.harm(a[:t],z[:t]),a[:t])
                    assert abs(tr.room[t]-(t+1-fees.sum()))<1e-8
                rows.append(dict(kind=name,run=good,h=h,**r))
    save('stress',rows)
def check_data():
    rows=[]
    for name,g in pd.read_csv('data/panels.csv').groupby('panel'):
        start=90 if name=='CFPB' else 96
        def sim(y,d):
            base,prop=make(y,d,start)
            z=(y[start:]-base)*np.where(prop>=base,1.,-1.);D=np.minimum(abs(prop-base),25)
            E=prev.experts(D,z,d[start:],12)
            return run_control(E,z,d[start:])[0]
        y=g.y.values;d=g.d.values;a=sim(y,d)
        for t in [start,len(y)//2,len(y)-2]:
            hide=np.arange(len(d))+d>t
            b=sim(np.where(hide,y+7,y),np.where(hide,len(y)+1,d))
            diff=np.max(abs(a[:t-start+1]-b[:t-start+1]))
            assert diff<1e-9
            rows.append(dict(panel=name,cut=t,changed=hide.sum(),max_diff=diff))
    save('causal',rows)
def vector():
    # Arbitrary bounded vector menus on the family separating C from Gamma in stage 09.
    rows=[];rng=np.random.default_rng(123)
    for n in [2,3,4]:
        T=n**6;idx=np.arange(T);t0=idx%n**4
        d=np.where(t0<n*n,n**4-t0,1)
        for strategy in ('uniform','adversarial'):
            q=Correction(3);errors=[];released=[[] for _ in idx]
            for i in idx:
                for j in released[i]:q.settle(j,errors[j])
                menu=rng.uniform(-1,1,(6,3));v=q.choose(i,np.ptp(menu,axis=0))
                pred=menu[np.argmax(menu@v)]
                y=menu[rng.integers(6) if strategy=='uniform' else np.argmax(np.linalg.norm(menu-pred,axis=1))]
                errors.append(y-pred)
                if i+d[i]<T:released[i+d[i]].append(i)
            rep=q.audit(np.array(errors),d,T<=800)
            rows.append(dict(n=n,T=T,strategy=strategy,gamma_upper=2*n**3,**rep))
    save('gap',rows)
if __name__=='__main__':
    save('lp',[lp(n) for n in range(1,6)])
    perturb();check_data();vector()
    print('Hidden schedules, causal inputs, budget and vector checks OK')
