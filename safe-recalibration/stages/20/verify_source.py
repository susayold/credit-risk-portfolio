"""Check traceability and formatting. This does not verify mathematical reasoning."""
from pathlib import Path
import csv,json,re,hashlib
from collections import Counter
old=Path('../19/manuscript.tex').read_text().splitlines()
s=Path('manuscript.tex').read_text()
notes=list(csv.reader(open('review_ranges.tsv'),delimiter='\t'))
coverage=[j for l,r,_,_ in notes for j in range(int(l),int(r)+1)]
assert coverage==list(range(1,len(old)+1))
labs=re.findall(r'\\label\{(.*?)\}',s)
used=re.findall(r'\\(?:eq)?ref\{(.*?)\}',s)
assert len(set(labs))==len(labs) and set(used)<=set(labs)
bib=re.findall(r'\\bibitem\[.*?\]\{(.*?)\}',s)
refs=list(csv.DictReader(open('references.csv')))
keys=[r['key'] for r in refs]
citations=[k for a in re.findall(r'\\cite[pt]?(?:\[.*?\])?\{(.*?)\}',s) for k in a.split(',')]
assert len(bib)==len(set(bib)) and set(citations)==set(bib)==set(keys)
for row in refs:
    assert row['citation_url'] in s.replace('\\_','_')
    assert re.fullmatch(r'[0-9a-f]{64}',row['sha256'])
abstract=s.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0]
keywords=s.split(r'\begin{keywords}')[1].split(r'\end{keywords}')[0].split(',')
running=s.split(r'\ShortHeadings{')[1].split('}')[0]
assert len(abstract.split())<=200 and len(keywords)==5 and len(running)<=50
pdf=Path('manuscript.pdf')
assert pdf.stat().st_size<5000000
statements=re.findall(r'\\begin\{(?:theorem|lemma|proposition)\}[^\n]*?\\label\{(.*?)\}',s)
assert statements[14:16]==['th:repair','prop:source']
report=dict(old_lines=len(old),review_ranges=len(notes),target_theorems=statements[14:16],
 abstract_tokens_whitespace=len(abstract.split()),running_head_characters=len(running),
 keyword_count=len(keywords),citation_counts=Counter(citations),bibitems=len(bib),
 cross_references=len(used),pdf_bytes=pdf.stat().st_size,
 missing_author_fields='Author names, corresponding postal address and email are not verified')
if Path('../19/manuscript.tex').exists():
    report['gd19_sha256']=hashlib.sha256(Path('../19/manuscript.tex').read_bytes()).hexdigest()
Path('results/trace.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(report)
