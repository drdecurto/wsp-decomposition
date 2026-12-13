```python
import json
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows[r['id']]=r
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
ws=[l for l in lines if l['failure']=='wrong_status']
for l in ws:
    gold=json.loads(rows[l['id']]['gold_response'])
    try: model=json.loads(l['response'])
    except Exception:
        print('UNPARSEABLE', l['id']); continue
    print(l['family'], l['view'], l['language'], 'gold_status', gold['status'], 'model_status', model['status'])
```