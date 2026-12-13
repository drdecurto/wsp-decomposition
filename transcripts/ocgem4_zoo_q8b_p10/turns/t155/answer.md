```python
# Hypothesis: Examine the 'failure' field in gen1 and see what goes wrong across families, views, and expected_status.
from collections import Counter, defaultdict

fail_col = Counter(r["failure"] for r in gen1)
print("Failure breakdown:", dict(fail_col))

# Breakdown of failure by family
fam_fail = defaultdict(Counter)
for r in gen1:
    fam_fail[r["family"]][r["failure"] if not r["correct"] else "CORRECT"] += 1

print("\nBy family:")
for fam, cnts in sorted(fam_fail.items()):
    print(f"  {fam:12s}: {dict(cnts)}")

# Breakdown of failure by view
view_fail = defaultdict(Counter)
for r in gen1:
    view_fail[r["view"]][r["failure"] if not r["correct"] else "CORRECT"] += 1

print("\nBy view:")
for v, cnts in sorted(view_fail.items()):
    print(f"  {v:18s}: {dict(cnts)}")
```