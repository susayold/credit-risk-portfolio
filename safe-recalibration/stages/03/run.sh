#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python prepare.py
python m6.py
python assess.py
python controls.py
python audit.py
