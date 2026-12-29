#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B bench.py summary "$work"
cmp measurements/summary.csv "$work/summary.csv"
for task in audit stress replay; do python -B "$task.py" "$work"; done
for f in results/*; do cmp "$f" "$work/$(basename "$f")"; done
echo 'Matched the archived summaries, action digests and diagnostics.'
