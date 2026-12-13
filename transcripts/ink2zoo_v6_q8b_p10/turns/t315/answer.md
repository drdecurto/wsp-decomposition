```python
# Summarize gen_1 (likely the paired both pass)
import json, collections
n=0; correct=0; fail=collections.Counter()
with open("gen_1.jsonl") as fh:
    for line in fh:
        d=json.loads(line); n+=1
        if str(d.get("correct"))=="True": correct+=1
        else: fail[d.get("failure")]+=1
print("gen_1 n=",n,"acc=",round(correct/n*100,2),"fails=",dict(fail))
```