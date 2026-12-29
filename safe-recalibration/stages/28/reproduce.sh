#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B panel.py summary "$work"
cmp measurements/summary.csv "$work/summary.csv"
python -B audit.py "$work"
python -B stress.py "$work"
for f in results/*;do cmp "$f" "$work/$(basename "$f")";done
if [[ ${1:-} != --quick ]]; then
  python -B panel.py replay "$work"
  python -B compare.py "$work"
  cut -d, -f1-3,7 "$work/fused.csv" > "$work/actual"
  cut -d, -f1-3,7 measurements/fused.csv > "$work/expect"
  cmp "$work/actual" "$work/expect"
fi
echo 'Stage 28 verification completed.'
