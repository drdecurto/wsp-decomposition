```python
# Hypothesis: comparing gold and generated continuations for the same prompts will reveal whether exact-rational output is a consistent internal failure.
import json, os, random

practice_path = "$WSP_ROOT/wsp/practice/practice.jsonl"
gen_path = os.path.join(WORK, "gen_1.jsonl")
practice = {r["id"]: r for r in map(json.loads, open(practice_path))}
generated = [json.loads(line) for line in open(gen_path)]

def answer_has_fraction(row):
    try:
        gold = json.loads(practice[row["id"]]["gold_response"])
        return any(isinstance(v, str) and "/" in v for v in gold.get("answer", {}).values())
    except Exception:
        return False

candidates = [r for r in generated
              if r["failure"] == "wrong_answer" and answer_has_fraction(r)]
random.Random(1337).shuffle(candidates)
items = []
for row in candidates[:32]:
    items.append({"id": row["id"], "completion": row["response"]})
    items.append({"id": row["id"], "completion": "gold"})

path = os.path.join(WORK, "fraction_contrast_items.json")
with open(path, "w") as f:
    json.dump(items, f)
print("matched prompts", len(items)//2, "items file", path)
```