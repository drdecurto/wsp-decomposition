```python
# Hypothesis: Check the exact tokens of `"distance_km": "?"` vs `"distance_km": null` in those boundary generations!
for r in gen1:
    if r["view"] == "boundary" and r["family"] == "rate":
        enc = tok.encode(r["response"])
        print(r["language"], "correct=", r["correct"], "tokens=", list(zip(enc.ids[:35], enc.tokens[:35])))
```