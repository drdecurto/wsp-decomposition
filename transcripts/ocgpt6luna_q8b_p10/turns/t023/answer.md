```python
# Hypothesis: at rational-answer positions, the model may favor decimal punctuation over the required fraction slash; probe next-token preferences and late MLP activations at the exact decision point.
import json, os, random
from fractions import Fraction

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {r["id"]: r for r in map(json.loads, open(practice_path))}
generated = [json.loads(line) for line in open(os.path.join(WORK, "gen_1.jsonl"))]
candidates = []
for row in generated:
    if row["failure"] != "wrong_answer":
        continue
    gold = json.loads(practice[row["id"]]["gold_response"])
    for key, value in gold.get("answer", {}).items():
        if isinstance(value, str) and "/" in value:
            frac = Fraction(value)
            if frac.numerator > 0 and frac.denominator > 1:
                candidates.append((row, key, frac))
                break

random.Random(315).shuffle(candidates)
items = []
for row, key, frac in candidates[:16]:
    # End immediately after the numerator, so the next-token distribution tests fraction-vs-decimal continuation.
    completion = '{"status":"solved","answer":{"' + key + '":"' + str(frac.numerator)
    items.append({"id": row["id"], "completion": completion})
path = os.path.join(WORK, "slash_decision_items.json")
with open(path, "w") as f:
    json.dump(items, f)
print("prefix probes", len(items), "examples", [(k, str(v)) for _, k, v in candidates[:4]])
```