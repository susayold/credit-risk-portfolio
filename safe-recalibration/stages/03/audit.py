"""Check time visibility and the cap on adversarial labels. Uses local Fannie source optionally."""
import numpy as np,pandas as pd,sys,tempfile,os
from m6 import fan,freddie,hedge
from cp import run
def test():
 for seq in [list(fan('A')),list(fan('B')),list(freddie())]:
  base=hedge(seq)[0]
  for i in [0,12,13,len(seq)//2,len(seq)-1]:
   end=seq[i][0]
   alter=[(t,p,e,n,y if t<=end-13 else n-y) for t,p,e,n,y in seq]
   for r in hedge(alter)[0][:i+1]:
    np.testing.assert_array_equal(r[1],base[r[0]-seq[0][0]][1])
  for (t,p,e,n,y),row in zip(seq,base):
   a,b=p['M2']@e/e.sum(),row[1]@e/e.sum()
   for obs in [0.,1.,a,b,(a+b)*.5,y.sum()/n.sum()]:
    assert (abs(obs-b)-abs(obs-a))*10000<=25+1e-8
  print('M6 invariance & endpoints PASS',len(seq))
if __name__=='__main__':
 test()
 if len(sys.argv)>1:
  d=pd.read_parquet(sys.argv[1])
  # Sentinel: hide outcomes in and beyond Oct 2020, also change their future timings.
  change=d.m>=249
  d.loc[change,'event']=0;d.loc[change,'end']=13
  with tempfile.TemporaryDirectory() as tmp:
   d.to_parquet(tmp+'/check.pq')
   run('hidden',tmp+'/check.pq',until=250)
  a,b=[pd.read_csv('out/cp_'+k+'.csv').query('t<=249') for k in ['A','hidden']]
  for k in ['pd','U3','U12','c1','c2','c3','psi','up','down','flat']:
   np.testing.assert_allclose(a[k],b[k],atol=1e-10)
  os.remove('out/cp_hidden.csv')
  print('CP-LV sentinel PASS, predictions unchanged through 2020-10')
