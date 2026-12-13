```python
import json
ids = [json.loads(l)['id'] for l in open('gen_2_original.jsonl')]
gold = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        d = json.loads(line)
        if d['id'] in set(ids): gold[d['id']] = d
for i in ids[:6]:
    g = gold[i]; gr = json.loads(g['gold_response'])
    print(g['family'], g['language'], g['view'], '| answer:', json.dumps(gr['answer'], ensure_ascii=False))
```