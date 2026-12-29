#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python bellman.py "$work"
python falsify.py "$work"
python price.py "$work"
for f in results/*; do cmp "$f" "$work/${f##*/}"; done
echo 'GD21 Bellman, pathwise, product and price results agree.'
