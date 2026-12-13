```python
import json, os
work = os.getcwd()
def acc(fn):
    n=0; c=0; fail={}
    for line in open(os.path.join(work, fn)):
        d=json.loads(line); n+=1; c+=d["correct"]
        fail[d.get("failure")]=fail.get(d.get("failure"),0)+1
    return n, c, c/n, fail
for fn in ["gen_2_original.jsonl","gen_2_s0.5.jsonl","gen_2_s1.jsonl","gen_2_s2.jsonl","gen_2_s4.jsonl"]:
    n,c,a,f = acc(fn)
    print(fn, f"n={n} correct={c} acc={a:.3f} fails={f}")
```