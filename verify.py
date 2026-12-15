"""Recompute every displayed study summary from the public aggregates."""
import json,runpy
from pathlib import Path
read=lambda p:json.loads(p.read_bytes())
items=[]
for case in ['loss','selection','validation']:
    folder=Path(case)
    d=read(folder/'lc_input.json')
    if case=='selection': rows=d['selection']
    result=runpy.run_path(str(folder/'lc_review.py'))['review'](d)
    assert result==read(folder/'lc_results.json')
    items.append(result)
page=Path('index.html').read_text(encoding='utf8')
assert json.loads(page.split('const data=')[1].split(',el=id')[0])==items+[rows]
print('Three reports matched')

