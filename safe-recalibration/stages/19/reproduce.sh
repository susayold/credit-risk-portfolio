#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c timed.sha256
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/stages/19/results" "$tmp/stages/19/measurements"
cp -r ../{13,15,17,18} "$tmp/stages/"
cp *.py "$tmp/stages/19/"
cp measurements/runs.csv "$tmp/stages/19/measurements/"
(
 cd "$tmp/stages/19"
 python games.py
 python windows.py
 python decoder.py
 python -c 'from pathlib import Path; from benchmark import summary; summary(Path("measurements"))'
 python stress.py "$@"
)
for f in results/* measurements/summary.csv;do cmp "$f" "$tmp/stages/19/$f";done
echo 'GD19 deterministic replay, LP checks and medians OK'
