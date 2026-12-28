"""Checks for the capped complexity in analytically solvable schedule families."""
import numpy as np
import pandas as pd
def main():
    rows=[]
    for n in [2,4,8,16,32,64]:
        T=n**4;k=n*n;long=n**3
        gamma1=long+np.sqrt(T-long)
        for name,r in [('immediate',0),('held',T),('mixed',long)]:
            # Jensen on singleton slots, with all mass on those slots if r<T.
            cap=r+min(T-r,np.sqrt(k*(T-r)))
            naive=min(T,np.sqrt(k)*(r+np.sqrt(T-r)))
            assert cap>=np.sqrt(k*T) and cap<=naive+1e-8
            rows.append([n,T,k,name,cap,naive,naive/cap])
    pd.DataFrame(rows,columns=['n','T','k','schedule','capped','global_clip','ratio']).to_csv('results/scales.csv',index=False)
    # Stress the lower construction over partial windows and truncated logs.
    for T in range(2,256):
        for b in [2.,min(T,3.99),min(T,5.),max(2.,.65*T),float(T)]:
            L=int(b//2)
            for k in [1,2,3,4,8,32,64,256,1000]:
                n=min(k,T//(2*L));B=min(b*np.sqrt(k),np.sqrt(b*T))
                assert B/6<=L*np.sqrt(n)<=B+1e-8
                assert n*np.sqrt(L)<=min(T,np.sqrt(k*T))
    print('Closed forms and saturation checks OK')
if __name__=='__main__':main()
