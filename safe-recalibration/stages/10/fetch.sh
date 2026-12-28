#!/usr/bin/env bash
set -euo pipefail
raw="${1:?specify an absolute directory outside git}"
mkdir -p "$raw"
for f in FY1991_FY2009 FY2010_Present;do
 curl --retry 2 -fsSL "https://data.sba.gov/sites/default/files/uploaded_resources/FOIA_504_${f}_asof_260930.csv" -o "$raw/$f.csv"
done
curl --retry 2 -fsSL 'https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/?date_received_min=2018-01-01&date_received_max=2019-12-31&product=Mortgage&format=csv&no_aggs=true' -o "$raw/cf.csv"
cd "$(dirname "$0")"
python aggregate.py "$raw"
