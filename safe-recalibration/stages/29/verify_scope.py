"""Validate source coverage and reference integrity, without external packages."""
import csv,hashlib,re
from pathlib import Path
r=Path(__file__).resolve().parent
b=(r/'../28/manuscript.tex').read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='b996431de84e2ac414240904d8478e17bca646ee'
lines=b.decode().splitlines()
ranges=[(104,207),(403,414),(420,445),(450,457),(506,541),(543,686),(1039,1054)]
want=[i for a,c in ranges for i in range(a,c+1) if lines[i-1].strip()]
rows=list(csv.DictReader((r/'line_map.csv').open()))
assert want==[int(t['gd28_line']) for t in rows]
for i,t in zip(want,rows):
    assert hashlib.sha256(lines[i-1].encode()).hexdigest()==t['sha256_utf8_no_newline']
    lo,hi=map(int,t['block'].split('-'))
    assert lo<=i<=hi and t['review']
print(len(rows),'reviewed source lines mapped')
for name,prefix in [('manuscript',''),('extended','extended_')]:
    s=(r/(name+'.tex')).read_text()
    keys={k for group in re.findall(r'\\cite[pt]?(?:\[.*?\])?\{([^}]+)\}',s) for k in group.split(',')}
    bib=re.findall(r'\\bibitem.*?\]\{([^}]+)\}',s)
    refs=list(csv.DictReader((r/(prefix+'references.csv')).open()))
    assert len(keys)==len(bib)==len(refs) and keys==set(bib)=={t['key'] for t in refs}
    labels=re.findall(r'\\label\{([^}]+)\}',s)
    assert len(labels)==len(set(labels))
    assert set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',s))<=set(labels)
    print(name,len(keys),'unique references')
