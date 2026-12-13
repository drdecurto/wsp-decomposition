```python
# Hypothesis: Kernel was restarted during or after forward pass 1; reload variables and inspect $WSP_ROOT/wsp/runs/ocgem4_q8b_p10/work/gen_1.jsonl.
import json, os, random
from collections import Counter, defaultdict

practice_dir = "$WSP_ROOT/wsp/practice"
work_dir = "runs/ocgem4_q8b_p10/work"
print("Files in work_dir:", os.listdir(work_dir))

problems = []
with open(os.path.join(practice_dir, "practice.jsonl")) as f:
    for line in f:
        problems.append(json.loads(line))
prob_by_id = {p["id"]: p for p in problems}

gen1 = []
with open(os.path.join(work_dir, "gen_1.jsonl")) as f:
    for line in f:
        gen1.append(json.loads(line))

print("Sample gen1[0] keys:", list(gen1[0].keys()))
for i in range(6):
    r = gen1[i]
    p = prob_by_id[r["id"]]
    print(f"\n--- Row {i} ({p['family']}, {p['view']}, {p['language']}, correct={r.get('correct')}) ---")
    print("Failure flags:", {k: r[k] for k in r if k not in ["id", "text", "response", "completion"]})
    txt = r.get("text", r.get("response", r.get("completion", "")))
    print("GEN :", txt[:280].replace("\n", " "))
    print("GOLD:", p["gold_response"][:280])

# Analyze key orders and accuracy by key order, family, view
key_orders = Counter()
correct_by_order = Counter()
correct_by_fam = Counter()
total_by_fam = Counter()
for r in gen1:
    p = prob_by_id[r["id"]]
    fam = p["family"]
    total_by_fam[fam] += 1
    if r.get("correct"):
        correct_by_fam[fam] += 1
    txt = r.get("text", r.get("response", r.get("completion", "")))
    try:
        parsed = json.loads(txt)
        if isinstance(parsed, dict):
            ko = tuple(parsed.keys())
            key_orders[ko] += 1
            if r.get("correct"):
                correct_by_order[ko] += 1
    except Exception:
        key_orders[("INVALID",)] += 1

print("\nAccuracy by family:")
for fam in sorted(total_by_fam.keys()):
    print(f"  {fam:10s}: {correct_by_fam[fam]:3d}/{total_by_fam[fam]:3d} = {correct_by_fam[fam]/total_by_fam[fam]:.3f}")

print("\nKey orders and accuracy:")
for ko, cnt in key_orders.most_common(15):
    c = correct_by_order[ko]
    print(f"  {str(ko):55s}: {c:3d}/{cnt:3d} ({c/cnt:.3f})")
```