```python
# Hypothesis: Inspect gen_1.jsonl (forward pass 1 results) and dev_512.json / val_512.json / sweep_128.json to understand the baseline failure modes and dataset splits.
from collections import Counter

print("len(gen1):", len(gen1))
print("gen1[0] keys:", gen1[0].keys())

# Summarize gen1 failures
status_counts = Counter()
fail_reasons = Counter()
by_view = Counter()
by_view_corr = Counter()
by_fam = Counter()
by_fam_corr = Counter()

for row in gen1:
    gid = row["id"]
    g = gold_map[gid]
    fam = g["family"]
    view = g["view"]
    by_view[view] += 1
    by_fam[fam] += 1
    if row["correct"]:
        by_view_corr[view] += 1
        by_fam_corr[fam] += 1
    else:
        for k in ["invalid_json", "wrong_schema", "wrong_status", "wrong_facts", "wrong_answer", "cut_at_max_tokens"]:
            if row.get(k):
                fail_reasons[k] += 1

print("Overall accuracy on gen_1:", sum(r["correct"] for r in gen1), "/", len(gen1), f"({100*sum(r['correct'] for r in gen1)/len(gen1):.2f}%)")
print("Fail reasons:", dict(fail_reasons))
print("\nAccuracy by view:")
for v in sorted(by_view.keys()):
    print(f"  {v:18s}: {by_view_corr[v]:3d}/{by_view[v]:3d} ({100*by_view_corr[v]/by_view[v]:.1f}%)")
print("\nAccuracy by family:")
for f_name in sorted(by_fam.keys()):
    print(f"  {f_name:18s}: {by_fam_corr[f_name]:3d}/{by_fam[f_name]:3d} ({100*by_fam_corr[f_name]/by_fam[f_name]:.1f}%)")
```