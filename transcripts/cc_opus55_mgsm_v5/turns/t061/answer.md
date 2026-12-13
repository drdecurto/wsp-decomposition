```python
# Hypothesis: the sw drop (0.49->0.44) in pass6 is noise or a specific failure category; inspect paired sw outcomes
import json, collections, glob, os
W='runs/cc_opus55_mgsm_v5/work'
def rd(p): return [json.loads(l) for l in open(p)]
o=rd(f'{W}/gen_6_original.jsonl'); e=rd(f'{W}/gen_6_edited.jsonl')
print(list(o[0].keys()))
eo={r['id']:r for r in o}; ee={r['id']:r for r in e}
ck=[k for k in o[0] if 'correct' in k or 'grade' in k]; print(ck)
```