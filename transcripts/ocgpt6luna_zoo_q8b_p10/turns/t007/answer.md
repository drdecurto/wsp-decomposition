```python
# Hypothesis: shared adapter directions across seeds isolate robust task-related changes; inspect these alongside the baseline failures.
import os, json, numpy as np, torch
work="$GROUP/cf/wsp/runs/ocgpt6luna_zoo_q8b_p10/work"
print("files",os.listdir(work)[:20])
gen=[json.loads(x) for x in open(work+"/gen_1.jsonl")]
print("record keys",gen[0].keys(),"records",len(gen))
for x in [z for z in gen if not z.get("correct",False)][:5]:
    print("id",x.get("id"),"failure",x.get("failure"),"gold",str(x.get("gold_response"))[:180],
          "got",str(x.get("response",x.get("completion",x.get("text"))))[:280])
```
