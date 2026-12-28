"""Use only time stamps and integrity fields. Release aggregate series only."""
from pathlib import Path
import pandas as pd, numpy as np, sys, hashlib
raw=Path(sys.argv[1]); audit=[]; panels=[]
def read(name,cols):
 f=raw/name
 with open(f,'rb') as fp:sha=hashlib.file_digest(fp,'sha256').hexdigest()
 g=pd.read_csv(f,usecols=cols,low_memory=False,encoding='latin1')
 audit.append(dict(source=name,sha256=sha,rows=len(g)))
 return g
def push(name,dates,N,y,end):
 dates=pd.DatetimeIndex(dates)
 d=np.searchsorted(dates,end,side='right')-np.arange(len(dates))
 if name.startswith('SBA'):d=(end.year-dates.year)*12+end.month-dates.month+1
 elif len(dates)==(dates[-1]-dates[0]).days+1:d=(end-dates).days+1
 assert min(d)>0
 panels.append(pd.DataFrame(dict(panel=name,date=dates.strftime('%Y-%m-%d'),n=N,y=y,d=d)))
records=[]
for period in ['FY1991_FY2009','FY2010_Present']:
 g=read(period+'.csv',['FirstDisbursementDate','ChargeOffDate'])
 a=pd.to_datetime(g.FirstDisbursementDate);b=pd.to_datetime(g.ChargeOffDate)
 good=a.dt.year.between(1992,2022)
 audit[-1].update(used=int(good.sum()),missing=int(a.isna().sum()),reverse=int((b<a).sum()))
 records.append(pd.DataFrame(dict(t=a[good].dt.to_period('M'),end=b.where(b>=a)[good].dt.to_period('M'))))
df=pd.concat(records);months=[];N=[];hits=[];close=[]
for month,g in df.groupby('t'):
 limit=month+36
 c=sorted(g.end[g.end<=limit])
 months.append(month);N.append(len(g));hits.append(len(c));close.append(c[2] if len(c)>=3 else limit)
months=pd.PeriodIndex(months);N=np.array(N);hits=np.array(hits)
assert len(months)==372
for name,y,end in [('SBA3',np.minimum(hits,3),pd.PeriodIndex(close)),('SBAall',hits,months+36)]:
 push(name,months.to_timestamp(),N,10000.*y/N,end.to_timestamp('M'))
g=read('cf.csv',['Date received','Product','Date sent to company','Complaint ID'])
assert g.Product.eq('Mortgage').all() and g['Complaint ID'].is_unique
a,b=[pd.to_datetime(g[c],utc=True,format='ISO8601').dt.tz_localize(None).dt.normalize() for c in ['Date received','Date sent to company']]
assert a.notna().all() and b.notna().all() and a.dt.year.between(2018,2019).all()
audit[-1].update(used=len(a),missing=0,reverse=int((b<a).sum()))
w=pd.DataFrame(dict(t=a,wait=(b-a).dt.days.clip(0,30))).groupby('t').wait
y=w.apply(lambda v:np.sort(v)[(len(v)-1)//2])
push('CFPB',y.index,w.size().values,24*y.values,y.index+pd.to_timedelta(y.values,unit='D'))
out=pd.concat(panels);out.to_csv('data/panels.csv',index=False)
pd.DataFrame(audit).to_csv('data/sources.csv',index=False)
print(audit);print(out.groupby('panel').agg({'n':['size','sum'],'d':['min','max'],'y':['min','max']}))
