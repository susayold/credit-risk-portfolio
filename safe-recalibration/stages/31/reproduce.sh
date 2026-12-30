#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
python -B verify_lean.py results
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B checks.py "$work"
cmp "$work/checks.json" results/checks.json
echo 'Exact regression results and recorded Lean inventory verified.'
case "${1:-}" in
  --lean) bash check_lean.sh ;;
  --configured) bash check_lean.sh --configured ;;
  '') echo 'To recompile Lean, pass --configured or --lean.' ;;
  *) exit 2 ;;
esac
