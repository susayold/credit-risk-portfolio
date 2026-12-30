#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [[ ${1:-} == --configured ]]; then
  run=(lean)
  project="$PWD/lean"
else
  project="$work/project"
  cp -r lean "$project"
  (cd "$project"; lake update; lake exe cache get Mathlib/Analysis/NormedSpace/HahnBanach/Separation.lean Mathlib/Data/Nat/Log.lean Mathlib/Data/Nat/Sqrt.lean Mathlib/Tactic/Ring.lean Mathlib/Tactic/Positivity.lean Mathlib/Tactic/Linarith.lean Mathlib/Tactic/FieldSimp.lean Mathlib/Data/Real/Basic.lean)
  run=(lake env lean)
fi
(
  cd "$project"
  "${run[@]}" --version | tee "$work/toolchain.txt"
  grep -q 'version 4.12.0,' "$work/toolchain.txt"
  for f in Minimax Probability Bits Audit;do
    "${run[@]}" -DwarningAsError=true "$f.lean" > "$work/$f.log" || { cat "$work/$f.log";exit 1; }
    echo "$f compiled"
  done
)
python -B verify_lean.py "$work"
for f in Minimax Probability Bits Audit;do cmp "$work/$f.log" "results/$f.log";done
