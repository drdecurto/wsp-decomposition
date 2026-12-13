```python
# Examine actual generation failures to decide priority; inspect gen_1.jsonl boundary and rate rows.
import os, json, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
p = os.path.join(work, "gen_1.jsonl")
rows = [json.loads(l) for l in open(p)]
print("n rows", len(rows), "keys", list(rows[0].keys()))
# grade fields
g = rows[0]
print("sample grade keys:", {k:g[k] for k in g if k in ("correct","status","family","view","language","failure")})
# aggregate failures
fc = collections.Counter()
for r in rows:
    if not r.get("correct"):
        fam = r.get("family"); view=r.get("view")
        fc[(fam,view)] += 1
print("\ntop failing (family,view):")
for k,c in fc.most_common(20):
    print(" ", k, c)
# look at a few boundary failures: print model text excerpt
bnd = [r for r in rows if r.get("view")=="boundary" and not r.get("correct")]
print("\nboundary failures:", len(bnd))
for r in bnd[:3]:
    print("---", r.get("family"), r.get("language"), "status_gold", r.get("gold_status"), "status_pred", r.get("pred_status"))
    txt = r.get("text") or r.get("completion") or ""
    print("   text:", txt[:300].replace("\n"," "))
```