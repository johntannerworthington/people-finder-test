#!/bin/bash
# Makes a separate folder for the second search (sales and marketing leaders, 400 companies), so its answers never mix with the first search
set -e
cd "$(dirname "$0")/../.."
[ -e second-search ] && { echo "second-search already exists"; exit 1; }
mkdir -p second-search/data second-search/code/check
cp code/*.py second-search/code/; cp code/check/*.py second-search/code/check/
cp code/second_search/titles.py second-search/code/titles.py
cp code/second_search/title_ok.py second-search/code/check/title_ok.py
cp data/companies-sales-marketing.json second-search/data/companies.json
echo 'Ready. Now: export V=second; cd second-search/code; then run the same steps as in the README.'
