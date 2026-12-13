```python
# Hypothesis: Inspect the boundary view across all 6 families in practice.jsonl to see what status each family has in the boundary view and other views.
by_fam_view_status = defaultdict(Counter)
for gid, g in gold_map.items():
    gold_obj = json.loads(g["gold_response"])
    by_fam_view_status[(g["family"], g["view"])][gold_obj["status"]] += 1

for (fam, v), cnts in sorted(by_fam_view_status.items()):
    if v in ["base", "boundary", "counterfactual"]:
        print(f"  {fam:10s} | {v:15s} -> {dict(cnts)}")
```