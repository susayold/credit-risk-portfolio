import pandas as pd,numpy as np
from sklearn.metrics import roc_auc_score,average_precision_score
def features(src):
 d=pd.read_csv(src,low_memory=False)
 assert len(d)==113937
 d=d[d.LoanOriginationDate.str[:7].between('2006-04','2013-02')&d.CreditScoreRangeLower.notna()&(d.LoanStatus!='Cancelled')].copy()
 date=pd.to_datetime(d.LoanOriginationDate.str[:10])
 d['m']=(date.dt.year-2000)*12+date.dt.month-1
 d=d.sort_values('m',kind='stable').reset_index(drop=True)
 first=pd.to_datetime(d.FirstRecordedCreditLine.str[:10],errors='coerce')
 hist=(pd.to_datetime(d.LoanOriginationDate.str[:10])-first).dt.days/365.25
 income=d.StatedMonthlyIncome.clip(lower=0)
 X=pd.DataFrame(dict(score=d.CreditScoreRangeLower,dti=d.DebtToIncomeRatio,missing=d.DebtToIncomeRatio.isna().astype(float),
  recent=d.InquiriesLast6Months,total=d.TotalInquiries,now=d.CurrentDelinquencies,past=d.DelinquenciesLast7Years,
  public=d.PublicRecordsLast10Years,public12=d.PublicRecordsLast12Months,open=d.OpenCreditLines,
  revolving=d.OpenRevolvingAccounts,pay=d.OpenRevolvingMonthlyPayment,income=income,amt=d.LoanOriginalAmount,
  ratio=d.LoanOriginalAmount/(12*income.replace(0,np.nan)),history=hist,home=d.IsBorrowerHomeowner.astype(float),
  t12=(d.Term==12).astype(float),t60=(d.Term==60).astype(float),repeat=(d.TotalProsperLoans.fillna(0)>0).astype(float),rate=d.BorrowerRate))
 m=d.m.to_numpy()
 assert len(d)==68927 and (m<84).sum()==5334 and (m>=96).sum()==52133
 dev=X[m<84];X=X.fillna(dev.median().fillna(0));dev=X[m<84]
 sd=dev.std(ddof=0).replace(0,1)
 x=((X-dev.mean())/sd).to_numpy(float)
 x=np.ascontiguousarray(np.column_stack([np.ones(len(x)),x]))
 tm=d.LoanFirstDefaultedCycleNumber.fillna(999).to_numpy(int)
 return x,m,tm,np.full(len(d),999)
def metrics(held):
 v=np.concatenate(held);y,p=v.T
 order=np.argsort(p);ece=sum(abs(y[i].sum()-p[i].sum()) for i in np.array_split(order,10))/len(y)
 f=dict(n=len(y),rate=y.mean(),auc=roc_auc_score(y,p),ap=average_precision_score(y,p),brier=((p-y)**2).mean(),ece=ece,cost=np.where(p<1/6,5*y,1-y).mean())
 print(f);pd.DataFrame([f]).to_csv('out/prosper.csv',index=False)
