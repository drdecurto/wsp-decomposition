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

# KEY INSIGHT: gold answers are RATIONAL STRINGS like "6050/37"
# but the model outputs DECIMALS like "163.54054054054054"
# 
# The grader compares numbers as exact rationals!
# So "10311.666666666666" != "30935/3" as an exact rational comparison!
#
# Let me verify: is the grader comparing decimal values or exact rational strings?

# Look at how many wrong answers have the same value but different format
# vs. how many are genuinely wrong arithmetic

# Also check: what formats does gold use?
formats = Counter()
for p in practice.values():
    try:
        g = json.loads(p["gold_response"])
        ans = g.get("answer", {})
        for v in ans.values():
            s = str(v)
            if "/" in s:
                formats["fraction"] += 1
            elif "." in s:
                formats["decimal"] += 1
            else:
                formats["integer_string"] += 1
    except:
        pass

print("Gold answer formats:", dict(formats))

# Check model formats on wrong answers
model_formats = Counter()
for d in gen:
    if not d["correct"] and d["failure"] == "wrong_answer":
        try:
            resp = json.loads(d["response"])
            ans = resp.get("answer", {})
            for v in ans.values():
                s = str(v)
                if "/" in s:
                    model_formats["fraction"] += 1
                elif "." in s:
                    model_formats["decimal"] += 1
                else:
                    model_formats["integer_string"] += 1
        except:
            model_formats["parse_error"] += 1

print("Model answer formats (wrong answers):", dict(model_formats))

# Correct answer formats
correct_formats = Counter()
for d in gen:
    if d["correct"]:
        try:
            resp = json.loads(d["response"])
            ans = resp.get("answer", {})
            for v in ans.values():
                s = str(v)
                if "/" in s:
                    correct_formats["fraction"] += 1
                elif "." in s:
                    correct_formats["decimal"] += 1
                else:
                    correct_formats["integer_string"] += 1
        except:
            correct_formats["parse_error"] += 1

print("Model answer formats (correct answers):", dict(correct_formats))
```