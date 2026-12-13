```python
import json, os
import numpy as np

# Summarize gen_2 sweep results: accuracy original vs each strength
def acc(path):
    n=0; c=0; fails={}
    for line in open(path):
        r=json.loads(line); n+=1; c+= r.get('correct', False)
        f=r.get('failure')
        if f: fails[f]=fails.get(f,0)+1
    return n, c, fails

for f in ['gen_2_original.jsonl','gen_2_s0.5.jsonl','gen_2_s1.jsonl','gen_2_s2.jsonl','gen_2_s4.jsonl']:
    n,c,fails = acc(f)
    print(f, f'{c}/{n} = {c/n*100:.1f}%', fails)
```