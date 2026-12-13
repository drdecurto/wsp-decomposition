```python
# Did the L19 steering change key order at all? 
import re
for f in ['gen_7_original.jsonl','gen_7_s1.jsonl','gen_7_s2.jsonl']:
    d_=rd(f); oc=Counter(tuple(re.findall(r'"(status|answer|facts|explanation)"\s*:',t)[:4]) for t in d_.response)
    print(f, oc.most_common(3))
```