```python
# Hypothesis: Check how the base model performs on boundary view for each of the 6 families in gen1!
bound_fam = defaultdict(Counter)
for r in gen1:
    if r["view"] == "boundary":
        bound_fam[r["family"]][r["failure"] if not r["correct"] else "CORRECT"] += 1
for fam, cnts in sorted(bound_fam.items()):
    print(f"  boundary | {fam:10s} -> {dict(cnts)}")
```