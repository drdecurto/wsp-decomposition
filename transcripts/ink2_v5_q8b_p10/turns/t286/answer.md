```python
import os, json
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
with open(W+"/gen_1.jsonl") as f:
    rows = [json.loads(l) for l in f]
shown=0
for r in rows:
    if r['family']=='mean' and r['failure']=='wrong_answer':
        p = idmap[r['id']]
        print("="*100)
        print("VIEW", r['view'], "LANG", r['language'])
        print("USER:", p['prompt'][1]['content'][:1500])
        print("GOLD:", p['gold_response'][:400])
        print("MODEL:", r['response'][:400])
        shown+=1
        if shown>=2: break
```