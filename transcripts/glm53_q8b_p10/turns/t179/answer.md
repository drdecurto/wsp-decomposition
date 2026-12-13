```python
import json
from collections import Counter

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
P = "$WSP_ROOT/wsp/practice"

gen = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        if line.strip():
            gen.append(json.loads(line))

practice = {}
with open(P + "/practice.jsonl") as f:
    for line in f:
        if line.strip():
            row = json.loads(line)
            practice[row["id"]] = row

# Look at prompts and the problem structure
# First, what does a prompt look like?
sample = list(practice.values())[0]
print("PROMPT STRUCTURE:")
print(json.dumps(sample["prompt"], ensure_ascii=False)[:2000])
print()

# Check what keys exist in practice rows
print("Practice row keys:", sorted(sample.keys()))
print()

# Let me look at the gold response structure more carefully  
# The key question: what do the actual answers look like?
# And what distinguishes correct from incorrect model responses?

# Analyze: among wrong_answer failures, is the model's arithmetic wrong,
# or is the answer format wrong (e.g., decimal instead of fraction)?
n_checked = 0
format_only = 0
value_wrong = 0
for d in gen:
    if d["failure"] != "wrong_answer":
        continue
    p = practice[d["id"]]
    gold = json.loads(p["gold_response"])
    try:
        resp = json.loads(d["response"])
    except:
        continue
    n_checked += 1
    
    gold_ans = gold.get("answer", {})
    model_ans = resp.get("answer", {})
    
    # Compare values
    gold_vals = set()
    for v in gold_ans.values():
        gold_vals.add(str(v))
    model_vals = set()
    for v in model_ans.values():
        model_vals.add(str(v))
    
    if gold_vals == model_vals:
        format_only += 1
    else:
        value_wrong += 1

print(f"Among wrong_answer failures (n={n_checked}):")
print(f"  Same value, different format: {format_only}")
print(f"  Different value: {value_wrong}")
```