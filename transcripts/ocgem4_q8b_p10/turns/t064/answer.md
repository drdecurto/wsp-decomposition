```python
# Hypothesis: Summarize gen1 failures by type, family, view, and key ordering.
print("Failures:", Counter(r["failure"] for r in gen1))
for fam in sorted(set(r["family"] for r in gen1)):
    sub = [r for r in gen1 if r["family"] == fam]
    print(f"Family {fam:10s}: {sum(r['correct'] for r in sub):3d}/{len(sub):3d} correct | {dict(Counter(r['failure'] for r in sub if not r['correct']))}")

for vw in sorted(set(r["view"] for r in gen1)):
    sub = [r for r in gen1 if r["view"] == vw]
    print(f"View   {vw:16s}: {sum(r['correct'] for r in sub):3d}/{len(sub):3d} correct | {dict(Counter(r['failure'] for r in sub if not r['correct']))}")

# Check key order in responses
key_orders = Counter()
for r in gen1:
    try:
        obj = json.loads(r["response"])
        if isinstance(obj, dict):
            key_orders[tuple(obj.keys())] += 1
    except:
        key_orders[("INVALID_JSON",)] += 1
print("Key orders:", key_orders)
```