import re,sys
from pathlib import Path
tot=0
for name,n in dict(Information=6,Cube=9,Signal=5,Game=4,Intervals=4,Geometry=5,Schedule=3,Randomized=3,Cost=4).items():
    s=Path('lean/'+name+'.lean').read_text()
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide|implemented_by)\b',s)
    names=re.findall(r'^theorem (\w+) ',s,re.M)
    lines=Path(sys.argv[1],name+'.log').read_text().splitlines()
    assert len(set(names))==len(names)==len(lines)==n
    for a,b in zip(names,lines):
        pre="'GD"+('32' if name=='Information' else '33')+"."+a+"' depends on axioms: ["
        assert b.startswith(pre) and b.endswith(']') and set(b[len(pre):-1].split(', '))<={'propext','Classical.choice','Quot.sound'}
    print(name,n)
    tot+=n
print('New declarations',tot-6)
