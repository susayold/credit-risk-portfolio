"""Optional MSI rebuild from FRED-MD historical CSV vintage; published current.csv may change."""
import pandas as pd,numpy as np
x=pd.read_csv("fred.csv",skiprows=[1]);x.index=pd.to_datetime(x.sasdate)
a=pd.DataFrame(dict(unemp=x.UNRATE.diff(12),spread=x.BAA-x.GS10,stock=-np.log(x["S&P 500"]).diff(12),claims=np.log(x.CLAIMSx).diff(12),pay=-np.log(x.PAYEMS).diff(12),ind=-np.log(x.INDPRO).diff(12),housing=-np.log(x.HOUST).diff(12)))
b=a.loc['1985':'2005']
idx=((a-b.mean())/b.std(ddof=0)).mean(axis=1,skipna=False).loc['2000-01':'2024-03']
assert len(idx)==291 and not idx.isna().any()
np.testing.assert_allclose(pd.read_csv('data/msi.csv').msi,idx,atol=1e-10)
print('MSI matches')
