```python
import json
p='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
rows={}
with open(p) as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows[r['id']]=r
wp='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lines=[json.loads(l) for l in open(wp+'gen_1.jsonl')]
u=[l for l in lines if l['view']=='units']
print(len(u))
for l in u[:6]:
    r=rows[l['id']]
    print('='*80)
    print('USER:', r['prompt'][-1]['content'])
    print('SYS:', r['prompt'][0]['content'][:400])
    print('GOLD:', r['gold_response'])
    print('MODEL:', l['response'][:400])
```