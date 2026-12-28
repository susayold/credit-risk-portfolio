#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for sample in A B; do
 mkdir -p "raw_$sample"
 cp "data/$sample.json" "raw_$sample/manifest.json"
 (cd "raw_$sample" && python ../download.py && python ../extract.py)
done
python build.py raw_A raw_B
bash run.sh
