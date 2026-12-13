```python
import json, collections

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# failure-category breakdown
cat = collections.Counter()
for r in rows:
    if r["correct"]:
        cat["correct"] += 1
    else:
        f = r.get("failure") or "other"
        cat[f] += 1
        # sub-split by view
for r in rows:
    pass

print("failure categories:")
for k, v in cat.most_common():
    print(f"  {k}: {v}")

print("\nfailure category by view:")
byview = collections.defaultdict(collections.Counter)
for r in rows:
    if not r["correct"]:
        byview[r["view"]][r.get("failure") or "other"] += 1
for v in sorted(byview):
    print(f"  {v}: {dict(byview[v])}")

print("\nfailure category by family:")
byfam = collections.defaultdict(collections.Counter)
for r in rows:
    if not r["correct"]:
        byfam[r["family"]][r.get("failure") or "other"] += 1
for v in sorted(byfam):
    print(f"  {v}: {dict(byfam[v])}")
```