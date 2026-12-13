```python
# Summarize gen_1 results (probably "both" pass, original model?) and sweep files
import json, collections
for f in ['gen_1.jsonl','gen_2_original.jsonl','gen_2_s0.5.jsonl','gen_2_s1.jsonl','gen_2_s2.jsonl','gen_2_s4.jsonl']:
    try:
        rows = [json.loads(l) for l in open(f)]
        n = len(rows)
        acc = sum(r['correct'] for r in rows)/n
        fails = collections.Counter(r['failure'] for r in rows if not r['correct'])
        print(f, n, 'acc=%.3f'%acc, dict(fails))
    except Exception as e:
        print(f, 'ERR', e)
```