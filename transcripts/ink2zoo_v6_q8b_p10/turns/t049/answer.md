```python
# Hypothesis check: full v2_random edit vs original on a practice subset, to see if LoRA deltas even help.
# Before spending a pass, look at gen_1 failure texts to understand error modes.
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wrong = [r for r in rows if r['failure']=='wrong_answer']
print(len(wrong))
for r in wrong[:3]:
    print('='*80)
    print(r['id'], r['view'], r['language'], r['family'])
    print(r['response'][:600])
```