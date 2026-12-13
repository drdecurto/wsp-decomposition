```python
# What did sweep 7 produce (broken) and what was gen_5 (145/256)?
R=[json.loads(l) for l in open('gen_7_s0.5.jsonl')]
print(R[0]['failure'], R[0]['response'][:300])
from collections import Counter
print(Counter(r['failure'] for r in R))
print(Counter(r['failure'] for r in R5), Counter(r['family'] for r in R5))
print(R5[0]['response'][:300])
cp=json.load(open('ceil_prompts.json')); print(len(cp), cp[0][-400:])
```