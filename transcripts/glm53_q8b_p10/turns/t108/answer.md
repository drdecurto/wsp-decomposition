"duration_h": "37", "facts": {...}, "status": "solved"}


Now I see the practice problem format: 
- `answer` contains fraction strings like `"6050/37"`  
- `facts` contains parsed facts as strings
- The status is `solved`

And I also see `kind`, `split`, `semantic_id` fields, so let me understand what those mean — and also what the gold responses look like for other statuses (needs_clarification, infeasible, unbounded). Let me also understand what "kind" means here.```python
# What are the different values for kind, split, view, family, status in gold_response?
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

print("kind:", Counter(p["kind"] for p in practice))
print("split:", Counter(p["split"] for p in practice))
print("source:", Counter(p["source"] for p in practice))
print("view:", Counter(p["view"] for p in practice))
print("family:", Counter(p["family"] for p in practice))

# Gold statuses
statuses = Counter()
for p in practice:
    g = p["gold_response"]
    if isinstance(g, str):
        g = json.loads(g)
    statuses[g.get("status", "?")] += 1
print("\nGold statuses:", dict(statuses))

# Semantic_id: how many unique semantic problems?
print("unique semantic_id:", len(set(p["semantic_id"] for p in practice)))
print("unique group_id:", len(set(p["group_id"] for p in practice)))
print("unique id:", len(set(p["id"] for p in practice)))
``````python
# Look at gold_response fields
import json
from collections import Counter

PRACT = "$WSP_ROOT/wsp/practice/practice.jsonl"
with open(PRACT) as f:
    practice = [json.loads(l) for l in f]

# Gold response statuses
statuses = Counter()
answer_keys = Counter()
for p in practice:
    g = p["gold_response"]
    statuses[g["status"]] += 1
    if g["status"] == "solved":
        answer_keys[tuple(sorted(g["answer"].keys()))] += 1

print("Gold statuses:", dict(statuses))
print("\nAnswer keys distribution (solved):")
for keys, count in answer_keys.most_common(10):
    print(f"  {keys}: {count}")
```