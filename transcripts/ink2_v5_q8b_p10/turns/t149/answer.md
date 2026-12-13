```python
import json
ids = [it['id'] for it in json.load(open('tf_items.json'))]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    if r['id'] in set(ids):
        gold[r['id']] = r
wrong = {i: (gold[i]['family'], gold[i]['view'], gold[i]['language']) for i in ids}
# check response lengths and failure modes in gen_1 for lanugage
from collections import Counter, defaultdict
rows = [json.loads(l) for l in open('gen_1.jsonl')]
print(Counter(r['language'] for r in rows if r['failure']=='cut_at_max_tokens'))
# response length by family
by = defaultdict(list)
for r in rows:
    by[r['family']].append(r['completion_tokens'])
for k,v in by.items():
    print(k, round(sum(v)/len(v),1))
```