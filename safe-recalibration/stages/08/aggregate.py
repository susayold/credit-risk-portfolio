"""Read only necessary columns. Never publish row data."""
import pandas as pd,numpy as np,hashlib,sys
from pathlib import Path
raw=Path(sys.argv[1]); audit=[]
def index(x):
 return x.dt.year*12+x.dt.month
def aggregate(name,start,N,files,cols):
 n=np.zeros((N,4),np.int64);k=n.copy()
 for file in files:
  f=raw/file
  with open(f,'rb') as fp: digest=hashlib.file_digest(fp,'sha256').hexdigest()
  rec=dict(source=name,file=file,sha256=digest,rows=0,eligible=0,missing_month=0,negative=0,other_status=0)
  for df in pd.read_csv(f,usecols=cols,chunksize=100000,encoding='latin1',low_memory=False):
   rec['rows']+=len(df)
   if name=='SBA':
    d=pd.to_datetime(df.FirstDisbursementDate,format='%Y-%m-%d',errors='coerce')
    end=pd.to_datetime(df.ChargeOffDate,format='%Y-%m-%d',errors='coerce')
    assert not (end.isna() & df.ChargeOffDate.notna()).any()
    keep=d.notna();event=(end>=d)&(index(end)<=index(d)+12)
    rec['negative']+=int((end<d).sum())
    b=np.searchsorted([50000,150000,350000],pd.to_numeric(df.GrossApproval,errors='coerce').fillna(np.inf),side='right')
   else:
    d=pd.to_datetime(df.issue_d,format='%b-%Y',errors='coerce')
    keep=df.term.str.strip()=='36 months'
    event=df.loan_status.str.endswith('Charged Off',na=False)
    rec['other_status']+=int((keep & (d.dt.year.between(2008,2014)) & ~df.loan_status.str.endswith(('Charged Off','Fully Paid'),na=False)).sum())
    b=df.grade.map(dict(A=0,B=1,C=2)).fillna(3).astype(int).values
   rec['missing_month']+=int(d.isna().sum())
   t=index(d)-(start*12+1);keep&=t.between(0,N-1)
   rec['eligible']+=int(keep.sum());ij=(t[keep].astype(int).to_numpy(),b[keep])
   np.add.at(n,ij,1);np.add.at(k,ij,event[keep].to_numpy().astype(int))
  audit.append(rec);print(rec,flush=True)
 assert (n.sum(1)>0).all()
 out=pd.DataFrame([dict(month=str(pd.Period(f'{start}-01')+i),band=j,n=n[i,j],hits=k[i,j]) for i in range(N) for j in range(4)])
 out.to_csv('data/'+name+'.csv',index=False)
aggregate('SBA',2000,300,['FY2000_FY2009.csv','FY2010_FY2019.csv','FY2020_Present.csv'],['FirstDisbursementDate','ChargeOffDate','GrossApproval'])
if (raw/'accepted.csv').exists() and (raw/'accepted.csv').stat().st_size==1675133810:
 aggregate('LC',2008,84,['accepted.csv'],['issue_d','grade','term','loan_status'])
pd.DataFrame(audit).to_csv('data/audit.csv',index=False)
