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

# Deep dive: among the 326 wrong_answer, how many are pure arithmetic errors
# vs. completely different values?
n_arith = 0
n_diff_struct = 0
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
    
    gold_vals = list(gold_ans.values())
    model_vals = list(model_ans.values())
    
    if gold_vals and model_vals:
        # Check if model's value is numerically close but formatted differently
        try:
            gv = float(gold_vals[0].replace(",", "."))
            mv = float(model_vals[0].replace(",", "."))
            if abs(gv - mv) < 1e-6:
                n_arith += 1
                continue
        except:
            pass
        n_diff_struct += 1

print(f"Arithmetic format (same numeric value): {n_arith}")
print(f"Different values: {n_diff_struct}")

# Check response formats: keys, types
print("\n=== RESPONDING MODEL FORMATS ===")
for i, d in enumerate(gen[:3]):
    print(f"\n--- Response {i+1} ---")
    print(f"family: {d['family']}, language: {d['language']}, view: {d['view']}")
    print(f"response: {d['response'][:400]}")
    print(f"correct: {d['correct']}, failure: {d['failure']}")
    print(f"finish_reason: {d['finish_reason']}, tokens: {d['completion_tokens']}")
```