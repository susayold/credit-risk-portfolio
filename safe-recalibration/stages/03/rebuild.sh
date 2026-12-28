#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p out
for i in A B; do
 mkdir -p raw_$i
 cp data/$i.json raw_$i/manifest.json
 (cd raw_$i; python ../download.py; python ../extract.py)
 python cp.py $i raw_$i/cohort.pq
 python cp.py smooth$i raw_$i/cohort.pq
done
python build.py raw_A raw_B
python download_fm.py
python makefm.py
curl -fsSL --retry 2 'https://raw.githubusercontent.com/chukwume/prosperloandata/220f5b5546f08eb920bfd535e5024a3ebe67dc6b/prosperLoanData.csv' -o prosper.csv
echo 'fce13408ac22e8201363e71e1a16d9795305f4aaf8c0f67efcd80424bc5b9e02  prosper.csv' | sha256sum -c -
python cp.py Prosper prosper.csv
bash run.sh
python audit.py raw_A/cohort.pq
