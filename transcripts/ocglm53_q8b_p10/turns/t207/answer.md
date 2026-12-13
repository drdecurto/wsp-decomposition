```python
# Reconstruct full picture: read code_171, pv2b variant prompts, system message, and recompute gen_1 baseline stats
import json, collections, os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
p=f'{W}/.kq/code_171.py'
print('=== code_171 ==='); print(open(p).read() if os.path.exists(p) else 'MISSING')
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
print('=== system message ===')
print(repr(rows[0]['prompt'][0]['content'][:1200]))
print('=== user message (en, base) ===')
for r in rows:
    if r['language']=='en' and r['view']=='base':
        print(repr(r['prompt'][1]['content'])); break
pv2b=json.load(open(W+'/pv2b_prompts.json')); m2b=json.load(open(W+'/pv2b_meta.json'))
seen=set()
for x,pr in zip(m2b,pv2b):
    v=x['v']
    if v in seen: continue
    seen.add(v)
    print('='*8,'variant',v)
    print(repr(pr[-420:]))
```