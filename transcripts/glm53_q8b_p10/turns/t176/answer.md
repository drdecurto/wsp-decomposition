```python
import json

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

# Check formats: how do gold answers look vs model answers?
# Sample some gold responses
print("=== GOLD RESPONSE SAMPLES ===")
for i in range(5):
    p = list(practice.values())[i]
    print(f"family={p['family']}, lang={p['language']}")
    print(f"gold: {p['gold_response'][:300]}")
    print()

# Check model response formats for wrong answers
print("=== MODEL RESPONSES (wrong_answer) ===")
wrong = [d for d in gen if not d["correct"] and d["failure"] == "wrong_answer"]
for i in [0, 1, 2]:
    d = wrong[i]
    print(f"family={d['family']}, lang={d['language']}")
    print(f"response: {d['response'][:300]}")
    print()

# Check correct responses format
print("=== CORRECT RESPONSES ===")
correct_responses = [d for d in gen if d["correct"]]
for i in [0, 1, 2]:
    d = correct_responses[i]
    print(f"family={d['family']}, lang={d['language']}")
    print(f"response: {d['response'][:300]}")
    print()
```