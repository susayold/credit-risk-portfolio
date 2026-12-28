"""Check all archived bytes and stage-level inventories without network or external libraries."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
def verify(f):
 n=0
 for line in f.read_text().splitlines():
  sha,rel=line.split(maxsplit=1)
  p=f.parent/rel.lstrip('*')
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=sha:
   raise ValueError(str(p))
  n+=1
 print(f.relative_to(root),n,'OK')
for f in sorted(root.glob('stages/*/SHA256SUMS')):verify(f)
verify(root/'MANIFEST.sha256')
