```python
# The gold answer is exact rational "36775/47" but model outputs decimal. Analyze answer format failures
import json
rows = [json.loads(l) for l in open("gen_1.jsonl")]
wa = [r for r in rows if r["failure"]=="wrong_answer"]
print("wrong_answer count:", len(wa))
# check how many wrong answers are decimals vs rationals
import re
dec = 0; rat = 0; other = 0
for r in wa:
    m = re.findall(r'"answer"\s*:\s*\{([^}]*)\}', r["response"], re.S)
    if m:
        body = m[0]
        if re.search(r'\d+/\d+', body): rat += 1
        elif re.search(r'\d+\.\d+', body): dec += 1
        else: other += 1
print("rat:", rat, "dec:", dec, "other:", other)
# compare with gold: load practice rows for these ids
```