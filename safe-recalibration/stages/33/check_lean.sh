#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
root=$PWD
cp -r lean "$w/src"
mkdir "$w/ole"
cd "$w/src"
case "${1:-}" in
  --configured) export LEAN_PATH="$w/ole:$LEAN_PATH";;
  --lake) lake update; lake exe cache get; export LEAN_PATH="$w/ole:$(lake env printenv LEAN_PATH)" ;;
  *) exit 2;;
esac
lean --version | grep 'version 4.12.0,'
for x in Information Cube Signal Game Intervals Geometry Schedule Randomized Cost;do
  lean -DwarningAsError=true -o "$w/ole/$x.olean" "$x.lean" > "$w/$x.log" || { cat "$w/$x.log";exit 1; }
  cmp "$w/$x.log" "$root/results/$x.log"
  echo "$x compiled"
done
cd "$root"
python -B verify.py "$w"
