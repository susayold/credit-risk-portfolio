#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
if [ -f repo/portfolio.py ]; then python github_check.py; fi
python download.py
python extract.py
python model.py
python summarize.py
python robust.py
python ages.py
python support.py
python replay.py
