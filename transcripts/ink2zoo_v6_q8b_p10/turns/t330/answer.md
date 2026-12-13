```python
# Compare alpha=1 backup vs alpha=4 current on the 100 sweep problems' saved texts (no forward needed)
import json, collections
def acc(f):
    n=0; c=0; fail=collections.Counter()
    with open(f) as fh:
        for line in fh:
            d=json.loads(line); n+=1
            if str(d.get("correct"))=="True": c+=1
            else: fail[d.get("failure")]+=1
    return n, c/n, dict(fail)
for f in ["gen_2_original.jsonl","gen_2_s1.jsonl","gen_2_s4.jsonl","gen_3_original.jsonl","gen_3_edited.jsonl"]:
    print(f, acc(f))
```