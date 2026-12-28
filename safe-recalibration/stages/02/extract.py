"""Convert verified Fannie Mae shards to first-report risk sets. No loan rows exported."""
import json, hashlib, concurrent.futures
from pathlib import Path
import pandas as pd, numpy as np, pyarrow.parquet as pq
cols='Loan_Identifier Monthly_Reporting_Period Current_Loan_Delinquency_Status Zero_Balance_Code Loan_Age Original_UPB Original_Interest_Rate Borrower_Credit_Score_at_Origination Original_Loan_to_Value_Ratio_LTV Debt_To_Income_DTI Original_Loan_Term'.split()
def extract(x):
 key=x['key']; path=Path('raw/'+key+'.pq')
 assert hashlib.sha256(path.read_bytes()).hexdigest()==x['sha256'], key
 d=pq.read_table(path,columns=cols,use_threads=False).to_pandas(date_as_object=False,use_threads=False)
 ids,uniq=pd.factorize(d[cols[0]])
 bounds=np.flatnonzero(ids[1:]!=ids[:-1])+1
 assert len(bounds)==len(uniq)-1 and ids.min()==0
 a,b=bounds[:-1],bounds[1:]
 month=d[cols[1]].to_numpy().astype('datetime64[M]').astype(int)+1970*12
 assert month.max()==2025*12+2
 h=np.arange(13); ix=a[:,None]+h; valid=ix<b[:,None];ix[~valid]=0
 order=month[ix]==month[a,None]+h
 u,v=pd.factorize(d[cols[2]])
 s=np.array([min(int(z),3) if z.isdigit() else 6 for z in v]+[6],dtype=np.int8)[u[ix]]
 z=d[cols[3]].fillna('').to_numpy()[ix]
 exit=(z!='')
 s=np.where((s!=3)&exit,np.where(z=='01',4,5),s).astype(np.int8)
 s[~(order&valid)]=6
 f=pd.DataFrame(dict(zip('age upb rate fico ltv dti term'.split(),[d[c].to_numpy()[a] for c in cols[4:]])))
 f['id']=np.asarray(uniq)[1:-1];f['m']=month[a]-24000
 f['part']=int(key.split('_')[1])
 ok=(s[:,0]<3)&~exit[:,0]&(f.upb>0)&f.age.between(0,6)
 mat=ok&f.m.between(0,290)
 first=np.c_[s[:,1:]>=3,np.ones(len(a),bool)].argmax(1)+1
 event=np.where(first==13,0,s[np.arange(len(a)),np.minimum(first,12)])
 f['end']=first;f['event']=event
 for j in range(12): f['s'+str(j)]=s[:,j]
 f=f.loc[mat]
 f.to_parquet('cache/'+key+'.pq',index=False)
 return dict(shard=key,rows=len(ids),within_shard_ids=len(uniq),edges_removed=2,entry_eligible=int(ok.sum()),at_risk=len(f),D3=int((f.event==3).sum()),exit=int(f.event.isin([4,5]).sum()),unknown=int((f.event==6).sum()),gap_or_out_of_order=int((valid&~order).any(1).sum()))
if __name__=='__main__':
 Path('cache').mkdir(exist_ok=True);Path('results').mkdir(exist_ok=True)
 xs=json.load(open('manifest.json'))
 with concurrent.futures.ProcessPoolExecutor(4) as pool: rows=list(pool.map(extract,xs))
 a=pd.DataFrame(rows);a.to_csv('results/quality.csv',index=False);print(a.sum(numeric_only=True))
 f=pd.concat([pd.read_parquet('cache/'+x['key']+'.pq') for x in xs],ignore_index=True)
 print(f.id.duplicated().sum(),f.m.min(),f.m.max(),f.groupby('part').size())
 assert f.id.is_unique
 f.drop(columns='id').to_parquet('cohort.pq',index=False)
