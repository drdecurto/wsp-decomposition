```python
# Hypothesis: Reload gen1 and gold_map after kernel restart and check accuracy by family and expected_status.
with open("gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]
dev_ids = set(r["id"] for r in gen1)
gold_map = {}
with open(f"{PRACTICE}/practice.jsonl") as f:
    for line in f:
        obj = json.loads(line)
        if obj["id"] in dev_ids:
            gold_map[obj["id"]] = obj

for fam in sorted(set(r["family"] for r in gen1)):
    sub = [r for r in gen1 if r["family"] == fam]
    corr = [r for r in sub if r["correct"]]
    corr_solved = [r for r in corr if r["expected_status"] == "solved"]
    corr_unsolved = [r for r in corr if r["expected_status"] != "solved"]
    tot_solved = sum(1 for r in sub if r["expected_status"] == "solved")
    tot_unsolved = sum(1 for r in sub if r["expected_status"] != "solved")
    print(f"Family {fam:10s}: total {len(corr):2d}/{len(sub):2d} | solved {len(corr_solved):2d}/{tot_solved:2d} | non-solved {len(corr_unsolved):2d}/{tot_unsolved:2d}")
```