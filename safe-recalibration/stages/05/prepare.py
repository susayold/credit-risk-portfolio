"""Optional raw ingestion. Only aggregated counts leave this step."""
import numpy as np,pandas as pd,json,hashlib
from pathlib import Path
for line in open('hash0'):
 h,p=line.split()
 assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def month(x):return x.dt.year*12+x.dt.month-1-2010*12
q=pd.read_csv('work/loans.zip',usecols=['LoanId','LoanDate','Country','ReportAsOfEOD','PartyId','DefaultDate'],parse_dates=['LoanDate','DefaultDate'])
assert q.LoanId.is_unique and q.LoanId.notna().all() and q.LoanDate.notna().all()
print(q.dtypes,q.ReportAsOfEOD.unique(),flush=True)
q.LoanId=q.LoanId.str.upper()
q=q.sort_values(['LoanDate','LoanId']).set_index('LoanId')
q['first']=~q.PartyId.duplicated()&q.PartyId.notna()
q['m']=month(q.LoanDate)
q['band']=q.Country.map({'EE':0,'FI':1}).fillna(2).astype(int)
q['def_age']=month(q.DefaultDate)-q.m
invalid=q.DefaultDate<q.LoanDate
print('earlier defaults',invalid.sum(),flush=True)
assert not invalid.any()
q['paid']=False
v=miss=pre=pos=0
for u in pd.read_csv('work/RepaymentsData.zip',chunksize=400000,usecols=['loan_id','Date','PrincipalRepayment','InterestRepayment','ReportAsOfEOD'],parse_dates=['Date']):
 assert u.Date.notna().all()
 v+=len(u)
 a=u[(u.PrincipalRepayment>0)|(u.InterestRepayment>0)]
 pos+=len(a)
 ix=q.index.get_indexer(a.loan_id.str.upper())
 ok=ix>=0;miss+=(~ok).sum()
 ix=ix[ok];d=a.Date.values[ok]
 val=d>=q.LoanDate.values[ix]
 pre+=(~val).sum()
 k=ix[val & (d.astype('datetime64[M]').astype(int)-40*12<=q.m.values[ix]+3)]
 q.iloc[np.unique(k),q.columns.get_loc('paid')]=True
print('transactions,positive,miss,prior',v,pos,miss,pre,flush=True)
out=[];audit=[]
for key,j,start in [('Bondora',q,36),('EE',q[q.Country=='EE'],84),('FI',q[q.Country=='FI'],84),('First',q[q['first']],36)]:
 j=j[j.m.between(start-36,162)]
 v0=j[j.m>=start]
 audit.append(dict(sample=key,start=start,months=v0.m.nunique(),n=len(v0),borrowers=v0.PartyId.nunique(),not_paid=(~v0.paid).sum(),defaults=(v0.def_age<=12).sum(),early=(v0.def_age<=3).sum(),missing_country=v0.Country.isna().sum()))
 b=j.assign(early=(j.def_age<=3).astype(int),default=(j.def_age<=12).astype(int),gap=(~j.paid).astype(int)).groupby(['m','band','early','gap']).agg(n=('default','size'),hits=('default','sum')).reset_index()
 out.append(b.assign(sample=key))
print(audit)
pd.concat(out).to_csv('data/bondora.csv',index=False)
pd.DataFrame(audit).to_csv('data/audit.csv',index=False)
