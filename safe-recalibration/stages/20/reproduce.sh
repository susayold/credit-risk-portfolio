#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
sha256sum -c protocol.sha256
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/19" "$work/20/results"
cp ../19/manuscript.tex "$work/19/"
cp *.py manuscript.tex manuscript.pdf references.csv review_ranges.tsv "$work/20/"
(
  cd "$work/20"
  python repair.py
  python source.py
  python verify_source.py
)
for f in results/*; do cmp "$f" "$work/20/$f";done
echo 'GD20 game, source and trace checks matched.'
