```python
import json, random
rows=[json.loads(l) for l in open('gen_1.jsonl')]
# print a few wrong_answer examples per family, short
random.seed(0)
byfam={}
for r in rows:
    byfam.setdefault(r['family'],[]).append(r)
for fam, lst in byfam.items():
    wrong=[r for r in lst if r['failure']=='wrong_answer']
    print('='*20, fam, len(wrong))
    for r in wrong[:3]:
        print('---', r['id'], r['language'], r['view'])
        print('model answer:', json.loads(r['response']).get('answer') if r['response'].strip().startswith('{') else r['response'][:100])
```