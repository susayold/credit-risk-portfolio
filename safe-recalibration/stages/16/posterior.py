"""Finite-support Bayes response and exact audit, all public histories grouped explicitly."""
from fractions import Fraction as Q
from random import Random
from collections import defaultdict,Counter
from pathlib import Path
import csv,json
rng=Random(161)
cnt=Counter()
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def gain(z,x):return abs(z)-abs(z-x)
def harm(z,x):return max(0,-gain(z,x))
def ledger(h,fees):
    b=h
    for f in fees:
        b=min(h,b+1-f)
        assert b>=0
    return b
def stream(T,h,m,bits,kind):
    z=[m*b for b in bits]
    r=[min(T,[i+1,i+1+bits[i]*2,4*(i//4+1),T,i+1+(sum(bits[i:])%4)][kind]) for i in range(T)]
    x=[];hist=[];G=[0]*3
    for t in range(T):
        caps=[ledger(h,[harm(z[i],x[i][j]) if r[i]<=t else x[i][j] for i in range(t)]) for j in range(3)]
        a=(min(m,caps[0]+1),min(m if t%4 in [1,2] else Q(0),caps[1]+1),Q(0))
        x.append(a)
        G=[G[j]+gain(z[t],a[j]) for j in range(3)]
        hist.append((tuple(x),tuple((i,r[i],z[i]) for i in range(t) if r[i]<=t)))
    return dict(x=x,z=z,r=r,J=G.index(max(G)),hist=hist,B=[h],f=[],res=[],act=[],drift=[],overflow=[],err=[],c=[],p=[],v=[],used=[],d=[],post=[],refund=[])
def check(rows,T,h,ep):
    m=2+ep
    n=len(rows)
    k=3
    for t in range(T):
        nodes=defaultdict(list)
        for a in rows:nodes[a['hist'][t]].append(a)
        for group in nodes.values():
            cnt['nodes']+=1
            def E(fn):return sum((fn(a) for a in group),Q(0))/len(group)
            p=[E(lambda a:a['J']==j) for j in range(k)]
            x=group[0]['x'][t]
            u=[v if E(lambda a:gain(a['z'][t],v))>=0 else Q(0) for v in x]
            def fees(a):return [harm(a['z'][t],v) for v in u]
            c=E(lambda a:dot(p,fees(a)))
            b=E(lambda a:dot(p,[gain(a['z'][t],v) for v in u]))
            assert 0<=b<=m-2*c
            if c>1:cnt['positive_excess_nodes']+=1
            if any(a['B'][-1]!=group[0]['B'][-1] for a in group):cnt['hidden_balance_nodes']+=1
            def before(a):
                return sum(harm(a['z'][i],v) if a['r'][i]<=t else v for i,v in enumerate(a['act']))
            pre=before(group[0])
            play=t+1-pre>=m
            if not play:cnt['skipped_nodes']+=1
            a0=group[0]
            d=max(0,sum(a0['v'])+play*(c-1)-sum(a0['d']))
            cnt['shrink_nodes']+=int(d>0)
            y=play*(1-d/c if c else 1)*dot(p,u)
            assert E(lambda a:gain(a['z'][t],y))>=b-m*(1-play)-ep*d
            assert E(lambda a:harm(a['z'][t],y))<=play*c-d
            z0=E(lambda a:a['B'][-1])
            err=E(lambda a:fees(a)[a['J']])-c
            overflow=E(lambda a:max(0,a['B'][-1]+1-fees(a)[a['J']]-h))
            cnt['overflow_nodes']+=int(overflow>0)
            for a in group:
                assert before(a)==pre
                assert before(a)+y<=t+1
                f=fees(a)
                a['f'].append(f)
                a['B'].append(min(h,a['B'][-1]+1-f[a['J']]))
                a['refund'].append([u[j]-f[j] for j in range(k)])
                C=[ledger(h,[a['f'][i][j]+(a['r'][i]>t)*a['refund'][i][j] for i in range(t+1)]) for j in range(k)]
                for j in range(k):
                    old=a['res'][-1][j] if t else h
                    assert f[j]-1<=old-C[j]+sum(a['refund'][i][j] for i in range(t) if a['r'][i]==t)-a['refund'][t][j]
                for name,val in dict(act=y,c=c,d=d,v=play*(c-1),post=z0,err=err,overflow=overflow,used=play,res=C,p=p,drift=c-1+err+overflow).items():
                    a[name].append(val)
                assert sum(a['v'])<=sum(a['d'])
                assert sum(a['d'])<=max(sum(a['c'][:j])-j for j in range(t+2))+a['used'].count(False)
            assert E(lambda a:a['B'][-1])==z0-group[0]['drift'][-1]
    variance=tel=budget=bias=tv=Q(0)
    for a in rows:
        a['post'].append(a['B'][-1]);a['p'].append([Q(a['J']==j) for j in range(k)])
        tau=next((j for j in range(T+1) if sum(a['overflow'][:j])>=ep*T/2),T)
        cnt['early_stop_paths']+=int(0<tau<T)
        M=mx=reserve=catch=Q(0)
        for t in range(T):
            pp=a['p'];diff=lambda j:sum(abs(b-c) for b,c in zip(pp[j],pp[t]))
            tv+=diff(a['r'][t]);bias+=abs(a['err'][t])
            reserve+=dot([v-u for v,u in zip(pp[t+1],pp[t])],a['res'][t])
            catch+=sum(dot([v-u for v,u in zip(pp[t],pp[j])],a['refund'][j]) for j in range(t) if a['r'][j]==t)
            assert sum(dot(pp[i],a['f'][i])-1 for i in range(t+1))<=h+reserve+catch
            if t<tau:
                z=a['post'][t];b=a['drift'][t]
                dm=a['post'][t+1]-z+b
                variance+=dm**2
                tel+=a['post'][t+1]**2-z**2+2*z*b-b*b
                M+=dm;mx=max(mx,M)
            assert sum(a['c'][:t+1])-t-1<=h+sum(map(abs,a['err']))+mx
        budget+=2*h*(ep*T+1+sum(map(abs,a['err'])))
    assert variance==tel and variance<=budget and bias<=m*tv
    cnt['priors']+=1;cnt['paths']+=n;cnt['issues']+=n*T
    return variance/n,bias/n,tv/n
if __name__=='__main__':
    table=[]
    for T in [6,11]:
        for h in map(Q,['0','1/2','2','5','20']):
            for ep in map(Q,['0','1/32','1/2','1']):
                for mix in range(6):
                    bits=[[rng.randrange(100)<rng.choice([42,61,69]) for t in range(T)] for _ in range(24)]
                    rows=[stream(T,h,2+ep,v,mix if mix<5 else rng.randrange(5)) for v in bits]
                    table.append([T,h,ep,mix,*check(rows,T,h,ep)])
    with open('results/prior.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('T h epsilon delays stopped_variance bias l1'.split());w.writerows(table)
    print(cnt)
    Path('results/posterior.json').write_text(json.dumps(cnt,sort_keys=True,indent=2)+'\n')
