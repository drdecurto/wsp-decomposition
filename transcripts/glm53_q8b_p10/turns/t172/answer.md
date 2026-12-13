```python
import json

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
P = "$WSP_ROOT/wsp/practice"

# Load generation results
gen = []
with open(W + "/gen_1.jsonl") as f:
    for line in f:
        if line.strip():
            gen.append(json.loads(line))

# Families and views in generation results
from collections import Counter
fam_counter = Counter(d["family"] for d in gen)
print("Families in gen results:", dict(fam_counter))

view_counter = Counter(d["view"] for d in gen)
print("Views in gen results:", dict(view_counter))

# Load practice data to get problem details  
practice = {}
with open(P + "/practice.jsonl") as f:
    for line in f:
        if line.strip():
            row = json.loads(line)
            practice[row["id"]] = row

print(f"\nPractice problems loaded: {len(practice)}")

# Check ID matching between gen results and practice data
gen_ids = set(d["id"] for d in gen)
practice_ids = set(practice.keys())
matches = gen_ids & practice_ids
print(f"ID matches: {len(matches)} out of {len(gen_ids)} gen IDs")

# Look at one practice problem in detail
if matches:
    sample_id = list(matches)[0]
    p = practice[sample_id]
    print(f"\nSample practice problem ({sample_id}):")
    print(f"  family: {p['family']}")
    print(f"  language: {p['language']}")
    print(f"  view: {p['view']}")
    print(f"  world: {json.dumps(p['world'], ensure_ascii=False)[:500]}")
    print(f"  gold_response: {json.dumps(p['gold_response'], ensure_ascii=False)[:500]}")
```