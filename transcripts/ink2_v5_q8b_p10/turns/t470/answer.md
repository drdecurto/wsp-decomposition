```python
import json, collections
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows[r['id']]=r
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
wf=[l for l in lines if l['failure']=='wrong_facts']
print(len(wf))
for l in wf:
    gold=json.loads(rows[l['id']]['gold_response'])
    try: model=json.loads(l['response'])
    except Exception:
        print('UNPARSEABLE', l['id']); continue
    gf=gold['facts']; mf=model.get('facts',{})
    diffs=[]
    for k in set(gf)|set(mf):
        if str(gf.get(k))!=str(mf.get(k)):
            diffs.append((k, gf.get(k), mf.get(k)))
    print(l['family'], l['view'], l['language'], diffs)
```