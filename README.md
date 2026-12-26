Americans filed an average of 207,000 new unemployment claims a week in 2026 up to late November, the fewest since 1969; the peak was 6.1 million in April 2020. Weekly initial claims for unemployment benefits since 1967, with continued claims and the insured unemployment rate. From the US Department of Labor, updated weekly.

## What stands out

- **Lowest since the late 1960s.** Seasonally adjusted initial claims averaged 207,000 a week in 2026 (January to late November); only 1968 and 1969 were lower. The week to 28 November 2026, at 181,000, was the lowest since May 1969.
- **The pandemic shock dwarfs every recession.** Claims reached 6.1 million in the week to 4 April 2020, nine times the previous record of 695,000 in October 1982. In 2009 they peaked at 665,000.
- **Recessions show up sharply here.** Yearly averages jumped from 218,000 in 2019 to 1.36 million in 2020, and were about 585,000 in 1982 and 575,000 in 2009.

## Data

### data/us-jobless-claims.csv

One row per week (more than 3,000 weeks, January 1967 to the latest report), by week-ending Saturday: initial claims (not seasonally adjusted, seasonally adjusted, four-week average and seasonal factor), the same for continued claims, the insured unemployment rate and covered employment (from 1971).

## Caveats

- **State programmes only.** The figures cover regular state unemployment insurance, not federal pandemic programmes such as Pandemic Unemployment Assistance in 2020-21.
- **Recent weeks lag.** The DOL report this comes from runs a few weeks behind the Thursday news release, and recent figures are revised.
- **Not unemployment.** Claims count people filing for benefits; many unemployed people never claim. For the unemployment rate see the BLS household survey.

## Source and licence

Source: US Department of Labor, Employment and Training Administration, Weekly Claims Data, national report (https://oui.doleta.gov/unemploy/claims.asp), downloaded 19 December 2026 with `scripts/fetch.sh`.

Licence: public domain, a work of the US federal government. Please credit the US Department of Labor.

## Upkeep

Updated weekly: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the report every Friday, rebuilds the CSV and commits it after the data gate passes.
