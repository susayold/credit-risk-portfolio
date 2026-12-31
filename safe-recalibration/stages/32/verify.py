import re,sys
from pathlib import Path
tot=0
for name,n in [('Information',6),('Spending',3),('Phases',5),('Width',10)]:
    s=Path('lean/'+name+'.lean').read_text()
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide|implemented_by)\b',s)
    names=re.findall('^theorem (\\w+) ',s,re.M)
    lines=Path(sys.argv[1],name+'.log').read_text().splitlines()
    assert len(set(names))==len(names)==len(lines)==n
    for a,b in zip(names,lines):
        pre="'GD32."+a+"' depends on axioms: ["
        assert b.startswith(pre) and b.endswith(']') and set(b[len(pre):-1].split(', '))<={'propext','Classical.choice','Quot.sound'}
    print(name,n)
    tot+=n
print('GD32',tot)
