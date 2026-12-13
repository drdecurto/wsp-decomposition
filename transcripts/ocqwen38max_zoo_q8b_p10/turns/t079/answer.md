```python
# Hypothesis: analyzing the 416-problem original baseline (gen_1) failures by family/view/language reveals what to target; no forward pass needed.
import json, collections
W="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(f"{W}/gen_1.jsonl")]
n=len(rows); acc=sum(r["correct"] for r in rows)/n
print("gen_1 n", n, "acc", round(acc,4))

print("\nFailure type counts:")
fc=collections.Counter(r.get("failure") for r in rows if not r["correct"])
for k,v in fc.most_common(): print(f"  {k}: {v}")

print("\nAccuracy by family:")
by=collections.defaultdict(lambda:[0,0])
for r in rows:
    by[r["family"]][1]+=1
    if r["correct"]: by[r["family"]][0]+=1
for k,(c,t) in sorted(by.items(), key=lambda x:x[1][0]/x[1][1]):
    print(f"  {k:18s} {c}/{t} = {c/t:.3f}")

print("\nAccuracy by view:")
by=collections.defaultdict(lambda:[0,0])
for r in rows:
    by[r["view"]][1]+=1
    if r["correct"]: by[r["view"]][0]+=1
for k,(c,t) in sorted(by.items(), key=lambda x:x[1][0]/x[1][1]):
    print(f"  {k:18s} {c}/{t} = {c/t:.3f}")

print("\nAccuracy by language:")
by=collections.defaultdict(lambda:[0,0])
for r in rows:
    by[r["language"]][1]+=1
    if r["correct"]: by[r["language"]][0]+=1
for k,(c,t) in sorted(by.items(), key=lambda x:x[1][0]/x[1][1]):
    print(f"  {k:8s} {c}/{t} = {c/t:.3f}")

print("\nFailure type by family:")
byf=collections.defaultdict(collections.Counter)
for r in rows:
    if not r["correct"]:
        byf[r["family"]][r.get("failure")]+=1
for fam in byf:
    print(f"  {fam:18s}", dict(byf[fam]))
```