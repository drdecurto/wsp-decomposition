```python
import json
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for f in ["gen_1.jsonl","gen_2_original.jsonl","gen_2_s1.jsonl","gen_2_s4.jsonl"]:
    lines=[json.loads(l) for l in open(os.path.join(W,f))]
    by_view={}
    for d in lines:
        v=d.get("view"); by_view.setdefault(v, [0,0]); by_view[v][0]+= d.get("correct",False); by_view[v][1]+=1
    print(f, {k:f"{a}/{b}" for k,(a,b) in sorted(by_view.items())})
```