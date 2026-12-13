```python
import os, json
W="$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
ed=os.path.join(W,"edited")
print("edited:", os.listdir(ed) if os.path.isdir(ed) else ed)
# summarize gen files
for f in ["gen_1.jsonl","gen_2_s0.5.jsonl","gen_2_s1.jsonl","gen_2_s2.jsonl","gen_2_s4.jsonl"]:
    path=os.path.join(W,f)
    if os.path.exists(path):
        lines=open(path).read().strip().split("\n")
        print(f, len(lines))
```