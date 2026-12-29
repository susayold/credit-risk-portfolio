#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c SHA256SUMS
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/stages/18/results" "$work/stages/18/measurements"
cp -r ../{13,15,17} "$work/stages/"
cp ./*.py "$work/stages/18/"
cp measurements/{matched,timings}.csv "$work/stages/18/measurements/"
(cd "$work/stages/18" && python audit.py && python independent.py && python stats.py)
for f in results/* measurements/*medians.csv;do cmp "$f" "$work/stages/18/$f";done
echo 'GD18 replay and median tables agree. The GD17 control must fail on the witness.'
