# Post hoc stress, deterministic alternative advice schedules on archived labels. Not the 7-expert primary design.
from run import *
def replay():
 data=pd.concat([pd.read_csv('gd5_predictions.csv'),pd.read_csv('gd3_ab.csv')],ignore_index=True)
 rows=[];details=[]
 for name,g in data.groupby('sample'):
  b=g.M2.values;y=g.truth.values;p=g.Any.values;T=len(g)
  for B in [1,5,10,25]:
   D=abs(p-b)/B;z=(y-b)*np.where(p>=b,1.,-1.)/B;d=13
   U=np.arange(T)%14
   E=np.minimum(D[:,None],np.array([np.ones(T),np.where(U==13,13,(U==12).astype(float))]).T)
   for e in E.T: check(e,z,1,d,12)
   a,i,tr=solve(E,z,12,d,13,verify=True)
   alt,_,_=solve(E,z,12,d,13,mode='clip')
   early,r2,tr2=solve(E,z,12,d,13,mode='early',verify=True)
   details.append(tr.assign(early=early,early_block=tr2.in_block,sample=name,beta=B,month=g.month.values,clip=alt))
   outrow=dict(sample=name,beta=B,early_length=r2['recovery'],early_jump=r2['max_jump'],early_triggers=r2['triggers'],early_full=r2['full'],**i)
   for k,x in [('adaptive',a),('early',early),('clip',alt),('uniform',E.mean(1))]:
    q=summary(x,z,d)
    outrow.update({k+'_'+f:v*(1 if f=='prefix' else B) for f,v in q.items()})
   rows.append(outrow)
 t=pd.DataFrame(rows);pd.concat(details).to_csv(out/'paired_trace.csv',index=False)
 t.to_csv(out/'paired_stress.csv',index=False)
 print(t.loc[t.triggers>0,['sample','beta','triggers','cuts','adaptive_mae','clip_mae','adaptive_down','clip_down']].to_string(index=False))
 print('triggers',t.triggers.sum(),'cases',(t.triggers>0).sum(),'full',t.full.sum(),'max jump',t.max_jump.max())
if __name__=='__main__': replay()
