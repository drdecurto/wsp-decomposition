```python
# Look at gold responses vs model on failing cases to find systematic arithmetic/format issues
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
ids = {r['id'] for r in rows}
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for i, line in enumerate(f):
        if i > 40000: break
        r = json.loads(line)
        if r['id'] in ids:
            gold[r['id']] = r
        if len(gold) == len(ids): break
print(len(gold))
wrong = [r for r in rows if r['failure']=='wrong_answer'][:5]
for r in wrong:
    g = gold.get(r['id'])
    print('='*80)
    print(r['id'], r['view'], r['language'])
    print('gold:', g['gold_response'][:300] if g else None)
    print('model:', r['response'][:300])
```