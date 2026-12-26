# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, statistics as st, collections
r=list(csv.DictReader(open('data/us-jobless-claims.csv')))
a=collections.defaultdict(list)
for x in r: a[x['week_ending'][:4]].append(int(x['initial_claims_sa']))
print(sorted((round(st.mean(v)), k) for k,v in a.items())[:4], {k: round(st.mean(a[k])) for k in ('1982','2009','2019','2020')})
print(max((int(x['initial_claims_sa']), x['week_ending']) for x in r))
print(max((int(x['initial_claims_sa']), x['week_ending']) for x in r if x['week_ending'] < '2020'))
print(max((int(x['initial_claims_sa']), x['week_ending']) for x in r if x['week_ending'][:4]=='2009'))
print(min((int(x['initial_claims_sa']), x['week_ending']) for x in r if x['week_ending'] >= '1970'), len(r), r[-1]['week_ending'])
PY
```

Expected: annual averages 1969 196,385; 1968 197,058; 2026 206,938 (48 weeks to 28 Nov); 1982 586k; 2009 574k; 2019 218k; 2020 1.358m. Peak 6,137,000 (2020-04-04); previous record 695,000 (1982-10-02); 2009 peak 665,000; min since 1970 181,000 (2026-11-28; last as low 1969-05-24, 180,000). 3,126 weeks to 2026-11-28.
