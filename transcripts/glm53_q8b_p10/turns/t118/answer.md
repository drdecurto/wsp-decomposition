```python
# Write initial notes to work/notes.md, then inspect gen_1 data
import json, os

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
os.makedirs(WORK, exist_ok=True)

with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    practice = [json.loads(l) for l in f]
print("Practice rows:", len(practice))

# Load gen_1 and inspect
gen1 = []
with open(os.path.join(WORK, "gen_1.jsonl")) as f:
    for line in f:
        gen1.append(json.loads(line))
print("gen_1 rows:", len(gen1))
print("Keys:", sorted(gen1[0].keys()))
```