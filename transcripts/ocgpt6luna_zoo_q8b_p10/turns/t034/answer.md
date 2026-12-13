```python
# Hypothesis: the prior trials may already identify a causal adapter component; inspect paired results and existing trial notes before spending passes.
import os,json,collections
w="$WSP_ROOT/wsp/runs/ocgpt6luna_zoo_q8b_p10/work"
for fn in ["gen_1.jsonl","gen_2_original.jsonl","gen_2_edited.jsonl","gen_4_original.jsonl","gen_4_edited.jsonl","gen_5_original.jsonl","gen_5_s-2.jsonl","gen_5_s-4.jsonl","gen_5_s2.jsonl","gen_5_s4.jsonl","gen_6_original.jsonl","gen_6_edited.jsonl"]:
    p=os.path.join(w,fn)
    if not os.path.exists(p): continue
    rows=[json.loads(x) for x in open(p)]
    print(fn, len(rows), "acc",round(sum(r["correct"] for r in rows)/len(rows),4),
          "failure",dict(collections.Counter(r.get("failure") for r in rows)))
for fn in ["trial_ids.json","trial2_ids.json","trial3_ids.json","trial4_ids.json"]:
    p=os.path.join(w,fn)
    if os.path.exists(p): print(fn,open(p).read()[:500])
```