#!/bin/sh
# Download the US Department of Labor's weekly claims report (national, 1967 to date) into archive/claims.html.
# The report is an HTML table served as .xls; DOL refuses browser user agents, so send the house one.
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive  # archive/ holds only the downloaded report, which is not committed
cd archive
year=$(date -u +%Y)
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -X POST \
  -d "level=us&final_yr=$((year + 1))&strtdate=1967&enddate=$year&filetype=xls" \
  -o claims.html https://oui.doleta.gov/unemploy/wkclaims/report.asp
