```python
# Hypothesis: gen_6/gen_8 tested earlier variants on diag subset; edit_v3 (current) is untested. Check id files and v3 meta.
import json, os
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
split=json.load(open(os.path.join(work,'split.json')))
print('split keys', list(split.keys()))
for k,v in split.items():
    print(k, type(v), len(v) if hasattr(v,'__len__') else v)
diag=json.load(open(os.path.join(work,'diag_ids.json')))
print('diag_ids', len(diag))
g1=json.load(open(os.path.join(work,'gen1_ids.json')))
print('gen1_ids', len(g1))
gen6=[json.loads(l)['id'] for l in open(os.path.join(work,'gen_6_original.jsonl'))]
print('gen6 ids', len(gen6), 'overlap with diag', len(set(gen6)&set(diag)), 'overlap with gen1', len(set(gen6)&set(g1)))
meta=json.load(open(os.path.join(work,'edit_v3','meta.json')))
print('v3 meta', json.dumps(meta, indent=1)[:2000])
```