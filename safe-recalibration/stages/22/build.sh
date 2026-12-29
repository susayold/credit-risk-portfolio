#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Build in a temporary directory to keep the archived PDF byte-identical.
dest=${1:-"$PWD/manuscript-rebuilt.pdf"}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp manuscript.tex "$work/"
if [[ -f jmlr2e.sty ]]; then
  cp jmlr2e.sty "$work/"
else
  curl -fsSL https://raw.githubusercontent.com/JmlrOrg/jmlr-style-file/master/jmlr2e.sty -o "$work/jmlr2e.sty"
fi
(
  cd "$work"
  echo 'a430a875d561235951800e4e21d2631e18ddf0b369646ec276f43ea5080f27c3  jmlr2e.sty' | sha256sum -c -
  for pass in 1 2 3; do
    pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
  done
)
cp "$work/manuscript.pdf" "$dest"
