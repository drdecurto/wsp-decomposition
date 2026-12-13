```python
import json, os
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for f in ["gen_1.jsonl","gen_2_original.jsonl","gen_2_s0.5.jsonl","gen_2_s2.jsonl","gen_2_s4.jsonl"]:
    path=os.path.join(W,f)
    lines=[json.loads(l) for l in open(path)]
    n=len(lines)
    acc=sum(1 for d in lines if d.get("correct"))/n
    fail={}
    for d in lines:
        f_=d.get("failure")
        fail[f_]=fail.get(f_,0)+1
    print(f, "n=",n, "acc=",round(acc,4), "fail=",fail)
```