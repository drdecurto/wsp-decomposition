```python
# Understand what gen_1 was: probably original model on 400 practice ids. Check its ids vs practice
import json
ids = [json.loads(l)['id'] for l in open('gen_1.jsonl')]
probs = {}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as fh:
    for line in fh:
        d = json.loads(line)
        probs[d['id']] = d
print('found', sum(1 for i in ids if i in probs))
splits = {}
for i in ids:
    splits[probs[i]['split']] = splits.get(probs[i]['split'],0)+1
print(splits)
```