```python
# Reconstruct: measure "does the explanation contain the gold fraction string" and "answer field == gold fraction" on gen_1 base view, by family.
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PR}
G1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
cnt=collections.Counter()
for r in G1:
    if r['view']!='base': continue
    g=json.loads(PM[r['id']]['gold_response'])
    ga=(g.get('answer') or {}).get('x') or list((g.get('answer') or {}).values())
    vals=[str(v) for v in (g.get('answer') or {}).values()]
    try: m=json.loads(r['response']); ex=str(m.get('explanation','')); ans=str(m.get('answer'))
    except: ex=''; ans=''
    for v in vals:
        cnt[(r['family'], 'v_in_expl' if v in ex else 'v_not_in_expl')]+=1
        cnt[(r['family'], 'v_in_ansfield' if v in ans else 'v_not_in_ansfield')]+=1
for k in sorted(cnt): print(k, cnt[k])
```