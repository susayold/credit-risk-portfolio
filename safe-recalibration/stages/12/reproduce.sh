#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p results
sha256sum -c protocol.sha256
(cd ../11 && python prices.py 7 && python independent.py)
python price_search.py
python audit.py
python robustness.py
python identities.py
