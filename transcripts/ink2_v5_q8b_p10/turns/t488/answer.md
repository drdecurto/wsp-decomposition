```python
# Compare model responses to gold for failing rows
import json, os
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
sample_ids = set(json.load(open('sample_ids.json')))
practice = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in sample_ids:
            practice[r['id']] = r
print(len(practice))
rows = [json.loads(l) for l in open('gen_1.jsonl')]
for r in rows[:6]:
    p = practice[r['id']]
    print('='*30, r['family'], r['view'], r['language'])
    print('GOLD:', p['gold_response'][:400])
    print()
```