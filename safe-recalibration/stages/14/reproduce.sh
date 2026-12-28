#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p results
sha256sum -c protocol.sha256
python stopping.py
python checks.py
python independently.py
python stress.py
(cd ../13 && python verify_price.py)
