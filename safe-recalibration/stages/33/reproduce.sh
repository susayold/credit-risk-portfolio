#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
python -B verify.py results
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
python -B checks.py > "$w/tests.json"
cmp results/tests.json "$w/tests.json"
echo 'Exact tests match.'
if [[ -n ${1:-} ]];then bash check_lean.sh "$1";fi
