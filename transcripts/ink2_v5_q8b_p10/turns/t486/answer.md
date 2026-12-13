```python
# Analyze failure patterns by family/view and look at examples
import json, collections, os
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
rows = [json.loads(l) for l in open('gen_1.jsonl')]
byfam = collections.Counter(); okfam = collections.Counter()
byview = collections.Counter(); okview = collections.Counter()
fail = collections.Counter(r['failure'] for r in rows if not r['correct'])
for r in rows:
    byfam[r['family']] += 1; okfam[r['family']] += r['correct']
    byview[r['view']] += 1; okview[r['view']] += r['correct']
print('family:', {f: f"{okfam[f]}/{byfam[f]}" for f in byfam})
print('view:', {v: f"{okview[v]}/{byview[v]}" for v in byview})
print('failure:', fail)
print('expected_status counts:', collections.Counter(r['expected_status'] for r in rows))
print('finish_reason:', collections.Counter(r['finish_reason'] for r in rows))
```