#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
python -B verify_lean.py results/lean.txt
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B checks.py "$work"
for name in checks.json cash_control.csv control.json; do cmp "$work/$name" "results/$name"; done
echo 'Exact tests and recorded Lean inventory verified.'
case "${1:-}" in
  --lean) bash check_lean.sh ;;
  --configured) bash check_lean.sh --configured ;;
  '') echo 'To rerun the Lean compiler, pass --lean or --configured.' ;;
  *) exit 2 ;;
esac
