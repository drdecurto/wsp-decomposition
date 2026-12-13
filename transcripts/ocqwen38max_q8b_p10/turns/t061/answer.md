```python
# Hypothesis: before spending more forward passes, inspect existing fwd/gen artifacts and split to choose the next causal measurement.
import os, json, glob
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
print("dirs:", sorted(os.listdir(work)))
for d in sorted(glob.glob(work + "/fwd_*")):
    meta = os.path.join(d, "meta.json")
    if os.path.exists(meta):
        m = json.load(open(meta))
        print("\n", d, {k: m[k] for k in list(m)[:8] if k not in ("files",)})
        if "note" in m: print("note:", str(m["note"])[:300])
        if "files" in m: print("files:", m["files"][:10])
g = sorted(glob.glob(work + "/gen_*.jsonl"))
print("\ngen files:", g)
if os.path.exists(work + "/split.json"):
    sp = json.load(open(work + "/split.json"))
    print("split keys:", sp.keys(), "diag", len(sp.get("diag", [])), "holdout", len(sp.get("holdout", [])))
```