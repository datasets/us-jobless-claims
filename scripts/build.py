"""Build data/us-jobless-claims.csv from archive/claims.html (US Department of Labor, weekly claims report).
    python3 scripts/build.py        (standard library only)

The report has one row per week (by week-ending date) and 11 value columns: initial claims not seasonally
adjusted, seasonal factor, seasonally adjusted and 4-week average; the same four for continued claims; the
insured unemployment rate (not adjusted, adjusted); covered employment. Future weeks carry only seasonal factors
and are dropped. Stops if the header layout changes, a date repeats or fewer than 3,000 weeks have data.
"""
import csv, datetime, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIELDS = ["week_ending", "initial_claims", "initial_claims_sa", "initial_claims_sa_4wk", "initial_seasonal_factor",
          "continued_claims", "continued_claims_sa", "continued_claims_sa_4wk", "continued_seasonal_factor",
          "insured_unemployment_rate", "insured_unemployment_rate_sa", "covered_employment"]


def fail(msg):
    raise SystemExit(f"build: {msg}")


text = (ROOT / "archive" / "claims.html").read_text(encoding="utf-8", errors="replace")
for col in ("nsa_initial_claims", "sf_initial_claims", "sa_initial_claims", "sa_4_week_initial_claims", "nsa_continued_claims",
            "sf_continued_claims", "sa_continued_claims", "cov_employment"):
    if f'id="{col}"' not in text:
        fail(f"header column {col} missing")
rows = [[html.unescape(re.sub(r"<[^>]+>", "", c)).strip().replace(",", "") for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S)]
out, seen = [], set()
for r in rows:
    if not r or not re.fullmatch(r"\d\d/\d\d/\d{4}", r[0]):
        continue
    if len(r) != 12:
        fail(f"row with {len(r)} cells: {r}")
    if not r[1]:  # future week: seasonal factors only
        continue
    date = datetime.datetime.strptime(r[0], "%m/%d/%Y").date().isoformat()
    if date in seen:
        fail(f"repeated week {date}")
    seen.add(date)
    nsa_i, sf_i, sa_i, sa4_i, nsa_c, sf_c, sa_c, sa4_c, iur, iur_sa, cov = r[1:]
    out.append(dict(zip(FIELDS, [date, nsa_i, sa_i, sa4_i, sf_i, nsa_c, sa_c, sa4_c, sf_c, iur, iur_sa, cov])))
if len(out) < 3000:
    fail(f"only {len(out)} weeks")
with open(ROOT / "data" / "us-jobless-claims.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/us-jobless-claims.csv: {len(out)} weeks, {out[0]['week_ending']} to {out[-1]['week_ending']}")
