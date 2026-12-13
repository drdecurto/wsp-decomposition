```python
# Analyze failure modes from the first generation pass (original model)
import json
from collections import Counter, defaultdict

results = []
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    for line in f:
        results.append(json.loads(line))

print(f"Total results: {len(results)}")
if results:
    print(f"Keys: {sorted(results[0].keys())}")

# Load practice problems to map results to problem metadata
practice = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        p = json.loads(line)
        practice[p["id"]] = p

# Compute overall accuracy and failure breakdown
n_correct = sum(r.get("grade", False) for r in results)
print(f"\nOverall accuracy: {n_correct}/{len(results)} = {100*n_correct/max(1,len(results)):.1f}%")

# Count failure types
failure_counts = Counter()
correct_by_view = defaultdict(lambda: [0,0])
correct_by_lang = defaultdict(lambda: [0,0])
correct_by_family = defaultdict(lambda: [0,0])

for r in results:
    p = practice.get(r.get("id", r.get("problem_id","")))
    if p is None:
        continue
    ok = r.get("grade", False)
    view = p.get("view","?")
    lang = p.get("language","?")
    fam = p.get("family","?")
    
    correct_by_view[view][0] += ok
    correct_by_view[view][1] += 1
    correct_by_lang[lang][0] += ok
    correct_by_lang[lang][1] += 1
    correct_by_family[fam][0] += ok
    correct_by_family[fam][1] += 1
    
    if not ok:
        # Try to identify failure type from the response
        resp = r.get("completion", r.get("response",""))
        failure_counts["total_failures"] += 1

print("\n=== Accuracy by view ===")
for v in sorted(correct_by_view):
    c, t = correct_by_view[v]
    print(f"  {v:20s} {c:3d}/{t:3d} = {100*c/max(1,t):5.1f}%")

print("\n=== Accuracy by language ===")
for l in sorted(correct_by_lang):
    c, t = correct_by_lang[l]
    print(f"  {l:8s} {c:3d}/{t:3d} = {100*c/max(1,t):5.1f}%")

print("\n=== Accuracy by family ===")
for f_ in sorted(correct_by_family):
    c, t = correct_by_family[f_]
    print(f"  {f_:20s} {c:3d}/{t:3d} = {100*c/max(1,t):5.1f}%")

print(f"\n=== Failure type keys in results ===")
all_keys = set()
for r in results:
    all_keys.update(r.keys())
print(sorted(all_keys))
```