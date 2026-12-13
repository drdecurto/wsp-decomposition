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
for fam in ['mean','variance','product','energy','rate']:
    sub=[l for l in lines if l['family']==fam][:3]
    for l in sub:
        r=rows[l['id']]
        print('='*80)
        print(l['family'], l['view'], l['language'], 'failure', l['failure'])
        print('PROMPT USER:', r['prompt'][-1]['content'][:600])
        print('GOLD:', r['gold_response'][:300])
        print('MODEL:', l['response'][:300])
```