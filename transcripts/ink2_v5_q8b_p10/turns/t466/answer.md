```python
import json, collections
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice':
            rows[r['id']]=r
# family x failure
for fam in ['affine','energy','mean','product','rate','variance']:
    sub=[l for l in lines if l['family']==fam]
    c=collections.Counter(l['failure'] for l in sub)
    print(fam, len(sub), dict(c), 'acc', sum(l['correct'] for l in sub)/len(sub))
```