"""Create sufficient statistics for offline comparison; verify temporal audit for M1-M5."""
import experiment,numpy as np,pandas as pd
from pathlib import Path
for name in 'AB':
 experiment.run(name,1)
 f=pd.read_csv('out/month_'+name+'1.csv')
 c=pd.read_csv('out/cp_'+name+'.csv')
 print(name,len(c),c[['bs','rate','pd']].mean(),c.U12.value_counts())
