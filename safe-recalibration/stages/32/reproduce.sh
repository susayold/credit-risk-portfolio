#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
python -B verify.py results
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python -B checks.py > "$work/tests.json"
cmp results/tests.json "$work/tests.json"
case "${1:-}" in
  --configured) cmd=(lean) ;;
  --lake) cp -r lean "$work/src"; (cd "$work/src" && lake update && lake exe cache get)
          cmd=(lake env lean);;
  '') echo 'Archived logs checked. Use --configured or --lake to run Lean.';exit 0;;
  *) exit 2;;
esac
src="$PWD/lean"
if [[ $1 == --lake ]];then src="$work/src";fi
(
cd "$src"
"${cmd[@]}" --version | grep 'version 4.12.0,'
for name in Information Spending Phases Width;do
  "${cmd[@]}" -DwarningAsError=true "$name.lean" > "$work/$name.log" || { cat "$work/$name.log";exit 1; }
  cmp "$work/$name.log" "$OLDPWD/results/$name.log"
done
)
python -B verify.py "$work"
