```python
# Hypothesis: Inspect gen1 summary, failure breakdown, and write initial notes.md so we don't lose context.
print("Total in gen1:", len(gen1))
print("Sample gen1 keys:", list(gen1[0].keys()))
outcomes = Counter()
for r in gen1:
    if r.get("correct"):
        outcomes["correct"] += 1
    else:
        outcomes[r.get("failure_reason", "unknown")] += 1
print("Outcomes:", outcomes)

# Check what keys are in gen1[0]
for k, v in gen1[0].items():
    if k != "text":
        print(f"  {k}: {v}")
    else:
        print(f"  text[:150]: {repr(v[:150])}")
```