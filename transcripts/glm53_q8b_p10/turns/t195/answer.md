```python
import json
from fractions import Fraction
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

# Let me check the raw response text carefully for correct responses.
# In particular, whether the grader is comparing raw text or parsed JSON.
correct_responses = [d for d in gen if d["correct"]]
print(f"Correct responses: {len(correct_responses)}")

# Show a few correct responses in full
for i in [0, 1, 2]:
    d = correct_responses[i]
    print(f"\n--- Response {i+1} ---")
    print(f"family: {d['family']}, language: {d['language']}")
    print(f"response: {d['response']}")
    print(f"finish: {d['finish_reason']}, tokens: {d['completion_tokens']}")

# Check: for wrong_answer cases, is it possible that the issue is that
# the model is outputting approximations (decimals) when gold requires exact fractions?
wrong_answer = [d for d in gen if d["failure"] == "wrong_answer"]
n_match = 0
n_no_match = 0
match_examples = []
no_match_examples = []
for d in wrong_answer:
    p = practice[d["id"]]
    gold = json.loads(p["gold_response"])
    try:
        resp = json.loads(d["response"])
    except:
        continue
    gold_ans = gold.get("answer", {})
    model_ans = resp.get("answer", {})
    if not gold_ans or not model_ans:
        continue
    gv = list(gold_ans.values())[0]
    mv = list(model_ans.values())[0]
    match_examples.append((d["id"], str(gv), str(mv)))

print(f"\nwrong_answer failures: {len(wrong_answer)}")
print(f"Examples with both gold and model values: {len(match_examples)}")
print("\nAll examples (gold | model):")
for pid, gv, mv in match_examples[:20]:
    print(f"  {gv} | {mv}")
```