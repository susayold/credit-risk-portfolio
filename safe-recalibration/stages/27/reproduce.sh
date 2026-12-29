#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B run.py summary "$work"
cmp measurements/summary.csv "$work/summary.csv"
python -B audit.py "$work"
python -B replay.py "$work"
for f in results/*; do cmp "$f" "$work/$(basename "$f")"; done
echo 'Stage 27 verified checksums, paired summaries, traces and all action digests.'
