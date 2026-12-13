```python
# Diagnose: what do s1 outputs look like (wrong_schema)? first keys and excerpts
s1=rd('gen_7_s1.jsonl'); o7=rd('gen_7_original.jsonl')
import re
fk=lambda t: re.findall(r'"(\w+)"\s*:',t)[:5]
print(collections.Counter(tuple(fk(r['response'])[:2]) for r in s1).most_common(6))
for r in [x for x in s1 if x['failure']=='wrong_schema'][:3]: print(repr(r['response'][:300])); print('---')
```