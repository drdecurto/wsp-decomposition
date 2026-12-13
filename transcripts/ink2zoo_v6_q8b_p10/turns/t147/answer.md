```python
import json
# Hypothesis: model emits "?" instead of null for missing facts in boundary view.
# Check a couple of full boundary responses
rows = [json.loads(l) for l in open('gen_1.jsonl')]
b = [r for r in rows if r['view']=='boundary' and r.get('failure')=='wrong_facts'][:3]
for r in b:
    print('id', r['id'], 'lang', r['language'])
    print(r['response'][:400])
    print('gold:', pract[r['id']]['gold_response'][:300])
    print('---')
```