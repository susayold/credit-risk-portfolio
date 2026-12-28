#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
mkdir -p work data
curl -fsSL --retry 2 'https://www.bondora.com/marketing/media/LoanData.zip' -o work/loans.zip
curl -fsSL --retry 2 'https://www.bondora.com/marketing/media/RepaymentsData.zip' -o work/RepaymentsData.zip
sha256sum -c hash0
python prepare.py
bash run.sh
