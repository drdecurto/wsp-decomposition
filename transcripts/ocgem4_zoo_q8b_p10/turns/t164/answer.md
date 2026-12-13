```python
# Hypothesis: Look at the boundary view and non-solved statuses in gen1 as well, so we have a complete picture of every failure mode.
for r in [x for x in gen1 if x["view"] == "boundary"][:6]:
    g = gold_map[r["id"]]
    print(f"*** BOUNDARY {r['family']} ({r['language']}) exp={r['expected_status']} fail={r['failure']} ***")
    print("  GOLD:", g["gold_response"])
    print("  PRED:", r["response"].replace("\n", " ")[:280])

print("\nExpected status distribution in gen1:")
exp_stat = Counter((r["expected_status"], r["failure"] if not r["correct"] else "CORRECT") for r in gen1)
for k, v in sorted(exp_stat.items()):
    print(f"  {k}: {v}")
```