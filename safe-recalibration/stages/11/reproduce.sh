#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p results
sha256sum -c protocol.sha256
python prices.py 7
python independent.py
(cd ../10 && python rational.py)
python audit.py
python scales.py
python posterior.py
python weighted_search.py
