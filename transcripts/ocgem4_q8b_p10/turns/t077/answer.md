```python
# Hypothesis: Look at the boundary view for each family in English and see how the model fails on boundary vs non-boundary!
for fam in ["affine", "energy", "mean", "product", "rate", "variance"]:
    b_rows = [r for r in gen1 if r["family"] == fam and r["view"] == "boundary"]
    print(f"=== BOUNDARY {fam} (total {len(b_rows)}, correct {sum(r['correct'] for r in b_rows)}) ===")
    print("  Failures:", dict(Counter(r["failure"] for r in b_rows if not r["correct"])))
    en_b = [r for r in b_rows if r["language"] == "en"] or b_rows
    r = en_b[0]
    p = practice_by_id[r["id"]]
    print("  USR :", p["prompt"][1]["content"])
    print("  GOLD:", p["gold_response"])
    print("  PRED:", r["response"][:300].replace("\n", " "))
```