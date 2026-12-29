#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS
sha256sum -c dependencies.sha256
python -B verify_scope.py
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B checks.py "$work"
cmp "$work/checks.json" results/checks.json
if [[ ${1:-} == --parent ]]; then bash ../28/reproduce.sh; fi
echo 'Stage 29 verification completed.'
