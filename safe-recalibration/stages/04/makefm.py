"""Construct deidentified monthly tables of the SFLLD age-12 task. No loan rows shared."""
import pandas as pd,numpy as np,pyarrow.parquet as pq
from pathlib import Path
T=84
allcounts=np.zeros((3,T,5,3),dtype='int64');audit=[]
for year in range(2013,2020):
 f=pq.ParquetFile(f'fm/{year}.pq');tot=0;ids=[]
 for data in f.iter_batches(batch_size=150000,columns=['loan_id','credit_score','first_payment_date','snapshot_dq','default_trigger_reason','y_target']):
  d=data.to_pandas()
  assert d.snapshot_dq.isin([0,1,2]).all() and d.y_target.isin([0,1]).all()
  yr=d.first_payment_date//100;mn=d.first_payment_date%100
  # Months routinely cross acquisition-year boundaries. Keep the current or prior vintage.
  good=((yr==year)|(yr==year+1))&yr.between(2013,2019)&mn.between(1,12)&d.credit_score.between(300,850)
  assert d.loan_id[good].str[1:3].eq(str(year)[-2:]).all();ids.extend(d.loan_id[good].tolist());tot+=int(good.sum())
  t=(yr[good]-2013)*12+mn[good]-1
  band=np.searchsorted([680,720,750,780],d.credit_score[good],side='right')
  i=(t*5+band)*3+d.snapshot_dq[good]
  y=d.default_trigger_reason[good].isin(['DQ_GE_3','DQ_AND_ZERO_BALANCE'])
  for j,a in enumerate([np.ones(len(i)),y,d.y_target[good]]):
   allcounts[j]+=np.bincount(i,weights=a,minlength=T*15).reshape(T,5,3).astype('int64')
 assert len(set(ids))==len(ids)
 print(year,f.metadata.num_rows,tot,flush=True)
 audit.append(dict(file=year,raw=f.metadata.num_rows,used=tot))
np.savez_compressed('data/fm.npz',n=allcounts[0],dq=allcounts[1],composite=allcounts[2])
pd.DataFrame(audit).to_csv('data/fm_audit.csv',index=False)
print(allcounts.sum((1,2,3)),allcounts[0].sum((1,2)).min())
