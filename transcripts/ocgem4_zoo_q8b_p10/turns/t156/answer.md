```python
# Hypothesis: Understand WHY wrong_answer happens (340/512 cases!) and WHY wrong_facts/wrong_status happens by comparing gold_response vs model response in gen1.
for fam in ["affine", "rate", "energy", "mean", "product", "variance"]:
    ex = [r for r in gen1 if r["family"] == fam and r["failure"] == "wrong_answer"][0]
    g = gold_map[ex["id"]]
    print(f"=== FAMILY: {fam} ({ex['language']}, {ex['view']}) ===")
    print("GOLD:", g["gold_response"][:280])
    print("PRED:", ex["response"].replace("\n", " ")[:280])
```