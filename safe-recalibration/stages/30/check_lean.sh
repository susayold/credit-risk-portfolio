#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
# Default to a clean external copy of the Lake project.
if [[ ${1:-} == --configured ]]; then
  lean --version
  lean -DwarningAsError=true lean/Audit.lean > "$work/output"
else
  cp -r lean "$work/project"
  (
    cd "$work/project"
    lake update
    lake exe cache get Mathlib/Tactic/Ring.lean Mathlib/Tactic/FieldSimp.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/Positivity.lean Mathlib/Data/Real/Basic.lean
    lake env lean --version
    lake env lean -DwarningAsError=true Audit.lean > "$work/output"
  )
fi
python -B verify_lean.py "$work/output"
cmp "$work/output" results/lean.txt
