import csv,statistics,sys
from pathlib import Path
folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path('measurements')
for basename,cols in [('timings',['T','K','schedule','mode']),('matched',['T','mode','variant'])]:
    groups={}
    for row in csv.DictReader(open(folder/(basename+'.csv'))):
        key=tuple(row[c] for c in cols)
        groups.setdefault(key,[]).append(row)
    with open(folder/(basename+'_medians.csv'),'w') as f:
        w=csv.writer(f,lineterminator='\n')
        fields=['total_ms','peak_MiB','regret']+(['p95_ms','certificate_steps'] if basename=='timings' else ['max_output_bits'])
        w.writerow(cols+['successes']+fields)
        for key,rows in groups.items():
            good=[r for r in rows if r['status']=='ok']
            w.writerow([*key,len(good),*[statistics.median(float(r[field]) for r in good) if good else '' for field in fields]])
