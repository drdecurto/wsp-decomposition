```python
import json, collections

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

n = len(rows)
acc = sum(r["correct"] for r in rows) / n
print(f"rows={n} accuracy={acc:.3f}")

fail = [r for r in rows if not r["correct"]]
print("\nfailure breakdown:")
fc = collections.Counter(r["failure"] for r in fail)
for k, v in fc.most_common():
    print(f"  {k}: {v}")

print("\nfailures by view:")
vc = collections.Counter((r["view"], r["failure"]) for r in fail)
for k, v in sorted(vc.items()):
    print(f"  {k}: {v}")

print("\naccuracy by family:")
for fam in sorted(set(r["family"] for r in rows)):
    sub = [r for r in rows if r["family"] == fam]
    print(f"  {fam}: {sum(r['correct'] for r in sub)}/{len(sub)}")

print("\naccuracy by view:")
for v in sorted(set(r["view"] for r in rows)):
    sub = [r for r in rows if r["view"] == v]
    print(f"  {v}: {sum(r['correct'] for r in sub)}/{len(sub)}")

print("\naccuracy by language:")
for l in sorted(set(r["language"] for r in rows)):
    sub = [r for r in rows if r["language"] == l]
    print(f"  {l}: {sum(r['correct'] for r in sub)}/{len(sub)}")
```