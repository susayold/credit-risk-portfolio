"""Check the strict Lean log against the declaration inventory."""
from pathlib import Path
import re,sys
s=Path('lean/Audit.lean').read_text()
assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',s)
names=re.findall('^theorem (\\w+) ',s,re.M)
assert len(names)==len(set(names))==30
log=Path(sys.argv[1]).read_text().splitlines()
assert len(log)==len(names)
for name,line in zip(names,log):
    assert line=="'GD30."+name+"' depends on axioms: [propext, Classical.choice, Quot.sound]",line
print('Lean declaration and axiom inventory verified:',len(names))
