"""Find small integer multiples of a tentative nonnegative dual vector.
The only acceptance criterion is the exact objective after integerization.
"""
import numpy as np
from hunt import lower,json,gzip,F,Path
def snap(doc):
    u=doc['common']['dual']
    x=np.array([float(F(w)) for w in u.values()])
    ratio=x/min(x)
    tests=np.arange(1,10001)[:,None]*np.unique(ratio)
    i=1+np.argmax(np.max(abs(tests-np.round(tests)),axis=1)<0.02)
    v={key:str(round(i*weight)) for key,weight in zip(u,ratio)}
    new={**doc,'common':{'dual':v}}
    a=lower(doc);b=lower(new)
    print('old',float(a),'candidate',b,float(b),'scale',i)
    return new if b>=a else doc
if __name__=='__main__':
    path=Path('results/ten.json.gz')
    doc=snap(json.loads(gzip.decompress(path.read_bytes())))
    path.write_bytes(gzip.compress(json.dumps(doc).encode(),mtime=0))
