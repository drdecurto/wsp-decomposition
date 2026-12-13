```python
# Look at overall failure mode distribution by family/view and identify the dominant family of errors
import json, collections, os
wd = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
rows = [json.loads(l) for l in open(os.path.join(wd, 'gen_1.jsonl'))]
by_fam = collections.Counter((r['family'], r['failure']) for r in rows)
for fam in sorted(set(r['family'] for r in rows)):
    tot = sum(v for (f, _), v in by_fam.items() if f == fam)
    corr = sum(1 for r in rows if r['family'] == fam and r['correct'])
    print(fam, 'n=', tot, 'correct=', corr)
print()
by_view = collections.Counter()
corr_view = collections.Counter()
for r in rows:
    by_view[r['view']] += 1
    if r['correct']: corr_view[r['view']] += 1
for v in sorted(by_view):
    print(v, corr_view[v], '/', by_view[v])
```