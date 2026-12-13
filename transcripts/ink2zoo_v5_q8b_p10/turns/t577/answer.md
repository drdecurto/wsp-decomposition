Baseline: 70/512 ≈ 13.7% correct. Let me look at failure examples and the zoo.```python
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wa = [r for r in rows if r['failure']=='wrong_answer'][:2]
for r in wa:
    print(r['id'], r['language'], r['view'], r['family'])
    print(r['response'][:600])
    print('====')
```