"""Run from project root with four pinned files in repo/. No network or CI emulation."""
from pathlib import Path
import json,hashlib,importlib.util
import numpy as np,pandas as pd
pins={"measures.json":"ae1fb4a5544d70d7914f4438e1ab2d4008fefc6f","portfolio.json":"21af48602937e5b96e925557b00790a03211f0c9","portfolio.py":"e50887a6040c0ee39cc0b7294a2837b77ef205f9","protocol_zenodo.md":"f83ddd84ada84b21644a72d92b96714785cb7425"}
for fn,sha in pins.items():
 data=Path('repo/'+fn).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==sha
from repo import portfolio as model
d=json.load(open('repo/measures.json'))
assert model.build(d)==json.load(open('repo/portfolio.json'))
print('Four checksums verified. portfolio.build matches portfolio.json exactly.')
def mat(q,a,b):
 return np.asarray(model.migration(d['flows'][q],a,b)['counts'])[:3]
def risk(x):
 return x[:,3].sum()/x[:,:6].sum()
Path('results').mkdir(exist_ok=True)
diag=[];rates=[]
for q in d['flows']:
 for i,r in enumerate(mat(q,1,11)):
  rates.append(dict(quarter=q,start=i,known=r[:6].sum(),next=r[i+1],p_next=r[i+1]/r[:6].sum(),D3=r[3],p_D3=r[3]/r[:6].sum()))
for prev,q in [('2020Q2','2020Q4'),('2020Q4','2021Q2')]:
 for k in range(4,12):
  ref=mat(prev,1,6);history=mat(q,k-3,k-1);target=mat(q,k,k)
  current=target.sum(axis=1)
  known=target[:,:6].sum(axis=1);hit=target[:,3]
  for method,p in [('G1',np.repeat(risk(ref),3)),('G2',np.repeat(risk(history),3)),('G3',history[:,3]/history[:,:6].sum(axis=1))]:
   pred=current@p/current.sum()
   diag.append(dict(q=q,age=k,method=method,open_n=current.sum(),known=known.sum(),D3=hit.sum(),observed=risk(target),forecast=pred,ae_bp=1e4*abs(pred-risk(target)),brier=(hit@(1-p)**2+(known-hit)@p**2)/known.sum()))
pd.DataFrame(rates).to_csv('results/github_transitions.csv',index=False)
df=pd.DataFrame(diag);df.to_csv('results/github_test.csv',index=False)
print(df.groupby(['q','method'])[['ae_bp','brier']].mean().to_string(float_format=lambda x:'%.9f'%x))
print(df.groupby('method')[['ae_bp','brier']].mean().to_string(float_format=lambda x:'%.9f'%x))
