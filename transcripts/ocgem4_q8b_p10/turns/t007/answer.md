```python
# Hypothesis: CWD is already $WSP_ROOT/wsp/runs/ocgem4_q8b_p10/work! Copy our json files to "." and analyze gen_1.jsonl in detail.
import shutil
for fn in ["diag_512_ids.json", "splits.json", "val_512_ids.json"]:
    shutil.copy(os.path.join("runs/ocgem4_q8b_p10/work", fn), fn)

work_dir = "$WSP_ROOT/wsp/runs/ocgem4_q8b_p10/work"
gen1 = []
with open(os.path.join(work_dir, "gen_1.jsonl")) as f:
    for line in f:
        gen1.append(json.loads(line))

print("Sample gen1[0] keys:", list(gen1[0].keys()))
for i in range(8):
    r = gen1[i]
    p = prob_by_id[r["id"]]
    print(f"\n--- Row {i} ({p['family']}, {p['view']}, {p['language']}, correct={r.get('correct')}) ---")
    print("Meta:", {k: r[k] for k in r if k not in ["id", "text", "response", "completion"]})
    txt = r.get("text", r.get("response", r.get("completion", "")))
    print("PROMPT:", p["prompt"][1]["content"][:200].replace("\n", " "))
    print("GEN   :", txt[:280].replace("\n", " "))
    print("GOLD  :", p["gold_response"][:280])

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
    print(f"  {str(ko):60s}: {c:3d}/{cnt:3d} ({c/cnt:.3f})")
```