```python
# Inspect existing forward result folders and notes to see what measurements are available.
import os, json, glob
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
print([p for p in os.listdir(work) if not p.startswith('.')][:100])
for d in sorted(glob.glob(os.path.join(work, "fwd_*"))):
    meta = os.path.join(d, "meta.json")
    if os.path.exists(meta):
        m = json.load(open(meta))
        # compact
        keys = {k: (v if not isinstance(v, (list, dict)) else type(v).__name__+f" len={len(v)}") for k,v in m.items()}
        print("\n", d, keys)
        if "items" in m:
            print("items[:3]", m["items"][:3])
        if "texts" in m:
            print("texts[:3]", [str(t)[:80] for t in m["texts"][:3]])
    files = os.listdir(d)
    print(" files[:30]", files[:30])
```