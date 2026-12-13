```python
import os, json
def count_correct(filename):
    correct = 0
    total = 0
    with open(filename) as f:
        for line in f:
            d = json.loads(line)
            total += 1
            if d.get("correct"):
                correct += 1
    return correct, total

for f in ["gen_5_original.jsonl","gen_5_s0.5.jsonl","gen_5_s1.jsonl","gen_5_s2.jsonl","gen_5_s1.jsonl"]:
    if os.path.exists(f):
        c,t = count_correct(f)
        print(f, "correct", c, "total", t, "acc", c/t)
```