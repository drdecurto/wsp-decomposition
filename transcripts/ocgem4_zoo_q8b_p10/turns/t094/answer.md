```python
# Hypothesis: Inspect the exact fields of gen_1.jsonl to see how failures are recorded and what goes wrong in original generations.
print("Sample record keys:", gen1[0].keys())
print("Sample grade/error info:", {k: gen1[0][k] for k in gen1[0] if k not in ["prompt", "response", "text", "gold_response"]})
err_types = Counter()
for r in gen1:
    if not r["correct"]:
        g = r.get("grade", {})
        for k, v in g.items():
            if v is True or (isinstance(v, str) and k == "reason"):
                err_types[f"{k}:{v}"] += 1
print("Grade breakdown on incorrect:", err_types)
```