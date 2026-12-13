```python
# How often facts-first per condition
def first_key(r):
    import re
    m=re.match(r'\s*\{\s*"(\w+)"',r); return m.group(1) if m else None
for fn in ['gen_2_original.jsonl','gen_2_s1.jsonl','gen_2_s2.jsonl','gen_2_s4.jsonl','gen_3_s0.67.jsonl','gen_3_s1.33.jsonl']:
    s=[json.loads(l) for l in open(fn)]
    print(fn, collections.Counter(first_key(x['response']) for x in s).most_common(3), 'compact',np.mean([x['response'].startswith('{"') for x in s]).round(2), 'acc',np.mean([x['correct'] for x in s]).round(3))
```