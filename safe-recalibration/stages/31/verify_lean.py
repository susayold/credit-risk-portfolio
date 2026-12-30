"""Check source, axiom names and strict compiler output. Only check_lean.sh runs Lean."""
from pathlib import Path
import sys,re
src=Path('lean')
root=Path(sys.argv[1])
n=0
for name,k in [('Audit',30),('Probability',12),('Minimax',5),('Bits',14)]:
    source=(src/(name+'.lean')).read_text()
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide|implemented_by)\b',source)
    names=re.findall(r'^theorem (\w+) ',source,re.M)
    assert len(names)==len(set(names))==k
    lines=(root/(name+'.log')).read_text().splitlines()
    assert len(lines)==len(names)
    for thm,line in zip(names,lines):
        pre="'GD"+('30' if name=='Audit' else '31')+"."+thm+"' depends on axioms: ["
        assert line.startswith(pre) and line.endswith(']'),line
        assert set(line[len(pre):-1].split(', ')) <= {'propext','Classical.choice','Quot.sound'},line
    n+=k
    print(name,k,'declarations checked')
print('Total',n)
