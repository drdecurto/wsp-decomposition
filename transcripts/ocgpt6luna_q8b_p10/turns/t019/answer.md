```python
# Hypothesis: a tightly matched exact-rational versus decimal-answer contrast will isolate activations relevant to answer formatting better than comparing whole unrelated completions.
import json, os, random
from fractions import Fraction

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
practice = {r["id"]: r for r in map(json.loads, open(practice_path))}
generated = [json.loads(line) for line in open(os.path.join(WORK, "gen_1.jsonl"))]

pairs = []
for r in generated:
    if r["failure"] != "wrong_answer":
        continue
    gold = json.loads(practice[r["id"]]["gold_response"])
    answer = gold.get("answer", {})
    if not any(isinstance(v, str) and "/" in v for v in answer.values()):
        continue
    # Use only cases where a decimal rendering can be constructed for every answer value.
    decimal = {}
    for k, v in answer.items():
        try:
            decimal[k] = str(float(Fraction(v)))
        except Exception:
            break
    else:
        bad = dict(gold)
        bad["answer"] = decimal
        pairs.append((r["id"], json.dumps(gold, ensure_ascii=False), json.dumps(bad, ensure_ascii=False)))

random.Random(2301).shuffle(pairs)
items = []
for rid, gold, decimal in pairs[:8]:
    items.extend([{"id": rid, "completion": gold}, {"id": rid, "completion": decimal}])
path = os.path.join(WORK, "matched_rational_items.json")
with open(path, "w") as f:
    json.dump(items, f)
print("matched pairs", len(items)//2, "saved", path)
```