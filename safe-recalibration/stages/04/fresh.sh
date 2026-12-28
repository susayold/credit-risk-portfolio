#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p out
for q in A B C;do
 mkdir -p raw_$q
 cp data/$q.json raw_$q/manifest.json
 (cd raw_$q;python ../download.py;python ../extract.py)
 python -c "import build;build.build('raw_$q','$q')"
 python -c "import experiment;experiment.run('$q',1)"
 python cp.py $q raw_$q/cohort.pq
 cp out/forecasts_${q}1.npz out/month_${q}1.csv out/cp_$q.csv data/
 cp raw_$q/results/quality.csv data/quality_$q.csv
done
python - <<'PY'
from build import ids
L=[ids('raw_'+q,q) for q in 'ABC']
for i,x in enumerate(L):
 assert x.is_unique
 for y in L[:i]:assert not x.isin(y).any()
PY
python download_fm.py
python makefm.py
bash run.sh
