```python
# Hypothesis: Examine the structure of all 6 families across all views (especially boundary) in practice.jsonl, and check all failures in gen1.
# Let's see how each family works in practice.jsonl: what are its facts keys, answer keys, formulas, and boundary statuses?
fam_summary = defaultdict(lambda: {"statuses": Counter(), "views_status": defaultdict(Counter), "facts_keys": set(), "ans_keys": set()})
for pid, row in practice_by_id.items():
    fam = row["family"]
    vw = row["view"]
    gold = json.loads(row["gold_response"])
    st = gold["status"]
    fam_summary[fam]["statuses"][st] += 1
    fam_summary[fam]["views_status"][vw][st] += 1
    fam_summary[fam]["facts_keys"].add(tuple(sorted(gold["facts"].keys())))
    if st == "solved":
        fam_summary[fam]["ans_keys"].add(tuple(sorted(gold["answer"].keys())))

for fam, info in sorted(fam_summary.items()):
    print(f"=== {fam} ===")
    print("  facts_keys:", info["facts_keys"])
    print("  ans_keys  :", info["ans_keys"])
    print("  statuses  :", dict(info["statuses"]))
    print("  boundary  :", dict(info["views_status"]["boundary"]))
```