```python
import json, collections
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wf = [r for r in rows if r.get('failure')=='wrong_facts']
qs = collections.Counter()
for r in wf:
    try:
        m = json.loads(r['response'])
        for k,v in (m.get('facts') or {}).items():
            if isinstance(v,str) and '?' in v: qs['q']+=1
            elif v is None: qs['null']+=1
except Exception: pass
print(qs)
# how many wrong_facts are boundary view
print(collections.Counter(r['view'] for r in wf))
# what fraction of boundary rows are wrong_facts or wrong_status
b = [r for r in rows if r['view']=='boundary']
print('boundary', len(b), collections.Counter(r['failure'] for r in b))
```