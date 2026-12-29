#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c holdout.sha256
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B benchmark.py summary "$work"
cmp measurements/summary.csv "$work/summary.csv"
for name in boundary pacing entropy paired study;do python -B "$name.py" "$work";done
for f in results/*;do cmp "$f" "$work/$(basename "$f")";done
echo 'Stage 25 matched the archived summaries and all deterministic diagnostics.'
