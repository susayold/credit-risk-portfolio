"""Post hoc rate-only cap applied to other forecast rules, relative to same reference."""
import pandas as pd,numpy as np
a=pd.read_csv('out/monthly.csv');rows=[]
for name,d in a.groupby('sample'):
 r=d[d.model=='M2'].set_index('t')
 for model,g in d.groupby('model'):
  if model not in ['M3','M4','M5','Any','CP-LV','Aligned','M6','DirectStatus']:continue
  g=g.set_index('t')
  q=r.pd+np.clip(g.pd-r.pd,-.0025,.0025)
  ae=1e4*(q-r.rate).abs()
  h=(ae-r.ae).clip(lower=0)
  rows.append(dict(sample=name,model=model,mae=ae.mean(),downside=h.mean(),worst=h.max(),bad=(h>1e-9).sum(),objective=(ae+h).mean()))
x=pd.DataFrame(rows)
print(x.round(3).to_string(index=False));x.to_csv('out/capped.csv',index=False)
