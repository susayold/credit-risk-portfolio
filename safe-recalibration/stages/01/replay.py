"""Regenerate primary scores offline from the included 291 monthly aggregate tables."""
from model import *
from summarize import ci
z=np.load('results/counts.npz');tabs=z['exposure'],z['known'],z['hits']
assert np.all(tabs[0]>=tabs[1]) and np.all(tabs[1]>=tabs[2])
a=pd.DataFrame([evaluate(t,tabs,3) for t in range(48,T)])
b=pd.read_csv('results/monthly.csv').query("case=='main'").reset_index(drop=True)
assert (a.month==b.month).all()
for col in a.columns[1:]:np.testing.assert_allclose(a[col],b[col],rtol=1e-9,atol=1e-10)
for j in ['1','2','3']:
 print('M'+j,'Brier',a['bs'+j].mean(),'MAE(bp)',1e4*(a['pd'+j]-a.rate).abs().mean())
for v in [1e6*(a.bs2-a.bs3),1e4*((a.pd2-a.rate).abs()-(a.pd3-a.rate).abs())]:
 print('gain, interval',v.mean(),ci(v))
print('PASS: 243 paired forecasts reproduced')
