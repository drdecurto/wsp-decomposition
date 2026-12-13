```python
# Look at examples of each failing family
import json, os
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
rows = [json.loads(l) for l in open('gen_1.jsonl')]
seen = {}
for r in rows:
    fam = r['family']
    if seen.get(fam, 0) < 2:
        seen[fam] = seen.get(fam, 0) + 1
        print('='*20, fam, r['view'], r['language'], 'correct:', r['correct'])
        print(r['response'][:900])
        print()
```