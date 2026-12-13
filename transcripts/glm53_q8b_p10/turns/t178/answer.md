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

# 1. How do gold answers look? Format analysis
# Are they fractions like "6050/37"? Decimals?
gold_answer_formats = Counter()
for p in practice.values():
    gold = json.loads(p["gold_response"])
    ans = gold.get("answer", {})
    if not ans:
        gold_answer_formats["empty_answer"] += 1
    else:
        vals = list(ans.values())
        for v in vals:
            s = str(v)
            if "/" in s:
                gold_answer_formats["fraction"] += 1
            elif "." in s:
                gold_answer_formats["decimal"] += 1
            else:
                gold_answer_formats["integer_string"] += 1
print("Gold answer formats:", dict(gold_answer_formats))

# 2. Model answer formats on wrong answers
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

# 3. Correct answer formats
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