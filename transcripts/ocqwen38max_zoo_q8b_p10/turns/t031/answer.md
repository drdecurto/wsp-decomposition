```python
import os, json, torch, numpy as np

work_candidates = [
    "runs/ocqwen38max_zoo_q8b_p10/work",
    "$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work",
]
work = next((p for p in work_candidates if os.path.exists(p)), None)
print("work:", work)

if work is not None:
    entries = sorted(os.listdir(work))
    print("entries:", entries[:200])

    # Compact summary of generation/teacher dirs
    for e in entries:
        p = os.path.join(work, e)
        if e.startswith("gen_") and e.endswith(".jsonl"):
            with open(p) as f:
                n = sum(1 for _ in f)
            print(e, "lines", n, "size", os.path.getsize(p))
        elif e.startswith("fwd_"):
            if os.path.isdir(p):
                print(e, "dir", sorted(os.listdir(p))[:20])

    if os.path.exists(os.path.join(work, "notes.md")):
        print("---- notes.md ----")
        print(open(os.path.join(work, "notes.md")).read()[:4000])
    else:
        print("no notes.md")

# Current edit summary, one tensor at a time to limit memory
try:
    ed = edited()
    print("current edited tensors:", len(ed))
    for name in ed:
        orig = load_original(name)
        cur = load(name)
        d = cur - orig
        rel = float(d.norm() / (orig.norm() + 1e-12))
        print(f"{name} shape={tuple(d.shape)} delta_norm={float(d.norm()):.4g} orig_norm={float(orig.norm()):.4g} rel={rel:.4g} max={float(d.abs().max()):.4g}")
        del orig, cur, d
except Exception as e:
    print("edit summary failed:", e)

# Zoo adapter names/descriptions, compact
try:
    print("\nADAPTERS:", ADAPTERS)
    for a in ADAPTERS:
        desc = ZOO_INFO[a].get("description", "")
        print(a, "|", desc[:220])
except Exception as e:
    print("zoo info failed:", e)
```