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

# How big is the gap between original and gold format?
# Original model: fraction answers in 11/326 wrong cases; in correct cases, fraction is 21/52
# So model DOES sometimes use fraction format

# Let's count overall format usage
fmt_all = Counter()
for d in gen:
    try:
        resp = json.loads(d["response"])
        ans = resp.get("answer", {})
        for v in ans.values():
            s = str(v)
            if "/" in s:
                fmt_all["fraction"] += 1
            elif "." in s:
                fmt_all["decimal"] += 1
            else:
                fmt_all["integer_string"] += 1
    except:
        pass
print("All model answer formats:", dict(fmt_all))

# Look at examples of wrong answers where model produced decimal
# but gold was fraction
examples = []
for d in gen:
    if d["failure"] != "wrong_answer":
        continue
    p = practice[d["id"]]
    gold = json.loads(p["gold_response"])
    try:
        resp = json.loads(d["response"])
    except:
        continue
    gold_ans = gold.get("answer", {})
    model_ans = resp.get("answer", {})
    gold_val = list(gold_ans.values())[0] if gold_ans else None
    model_val = list(model_ans.values())[0] if model_ans else None
    if gold_val and model_val:
        examples.append((d["id"], str(gold_val), str(model_val)))

print(f"\nTotal wrong_answer examples with both gold and model values: {len(examples)}")

# Classify: exact fraction in gold, decimal in model
n_fraction_gold_decimal_model = 0
for pid, gv, mv in examples:
    if "/" in gv and "." in mv:
        n_fraction_gold_decimal_model += 1
print(f"gold fraction + model decimal: {n_fraction_gold_decimal_model}")
```