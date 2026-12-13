We have 9 forward passes left. The baseline is weak (14.8%), mostly wrong answers and substantial counterfactual/unit-view drops. I’ll inspect failure examples and compare adapter deltas before choosing a small causal intervention.```python
# Hypothesis: concrete error examples will distinguish arithmetic failures from fact extraction or output-contract failures.
import json, os
gen=[json.loads(x) for x in open("gen_1.jsonl")]
print("record keys",gen[0].keys(),"records",len(gen))
for x in [z for z in gen if not z.get("correct",False)][:8]:
    print("id",x.get("id"),"failure",x.get("failure"),"gold",str(x.get("gold_response"))[:180],
          "got",str(x.get("response",x.get("completion",x.get("text"))))[:280])
```