```python
import json, collections
gold={r['id']: r for r in [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]}
rows=[json.loads(l) for l in open('gen_1.jsonl')]
# find a boundary example gold
for r in rows:
    if r['view']=='boundary':
        g=gold[r['id']]
        print(g['id'], g['family'], g['view'])
        print('GOLD:', g['gold_response'])
        print('RESP:', r['response'][:400])
        break
# count wrong_facts failures where gold facts contain null
cnt=0; tot=0
for r in rows:
    if r['failure']=='wrong_facts':
        tot+=1
        g=json.loads(gold[r['id']]['gold_response'])
        if any(v is None for v in g['facts'].values()): cnt+=1
print('wrong_facts with null in gold:', cnt, '/', tot)
```