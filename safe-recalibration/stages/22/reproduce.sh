#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for name in movement events surplus diagnostic;do python -B "$name.py" "$work";done
for f in results/*;do cmp "$f" "$work/${f##*/}";done
echo 'GD22 interval, scalar, price, source and simulation checks matched.'
