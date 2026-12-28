"""Reset each January. Use complete contiguous 36-month windows without gaps."""
from reserve import *
x=pd.read_csv('out/monthly_checked.csv')
rows=[]
for q in 'ABC':
 g=x[x['sample']==q]
 for start in range(2006,2022):
  z=g[g.month>=str(start)+'-01'][:36]
  assert len(z)==36
  b=z.M2.values;y=z.rate.values;p=z.Any.values
  for B in [0.5,1,2]:
   for k in ['cap','split13','delayed']:
    v,h,a=account(b,p,y,None,None,B,k)
    rows.append(dict(sample=q,start=start,stress=(start<=2020<=start+2),budget=B,style=k,**stats(b,y,v)))
o=pd.DataFrame(rows)
o.to_csv('out/restart.csv',index=False)
f=o.query("budget==1").pivot(index=['sample','start','stress'],columns='style',values='mae').reset_index()
for q,g in f.groupby('sample'):
 for j in [g,g[~g.stress],g[g.start>=2016]]:
  print(q,len(j),((j.split13-j.delayed)>0).sum(),(j.split13-j.delayed).mean(),((j.cap-j.delayed)>0).sum())
