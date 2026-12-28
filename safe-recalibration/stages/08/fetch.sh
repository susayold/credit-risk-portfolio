#!/bin/bash
set -euo pipefail
work="${1:?choose a directory outside the repository}"
mkdir -p "$work"
for f in FY2000_FY2009 FY2010_FY2019 FY2020_Present;do
 curl -fSL --retry 2 "https://data.sba.gov/sites/default/files/uploaded_resources/FOIA_7a_${f}_asof_260930.csv" -o "$work/$f.csv"
done
curl -fSL --retry 2 'https://huggingface.co/datasets/codesignal/lending-club-loan-accepted/resolve/main/accepted_2007_to_2018Q4.csv' -o "$work/accepted.csv"
python aggregate.py "$work"
