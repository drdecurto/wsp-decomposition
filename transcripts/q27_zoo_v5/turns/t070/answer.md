

This is extremely clarifying. Let me reconcile the key facts I've learned, then verify my current edit and set up a clean held-out evaluation.

**Key findings so far:**
- Baseline (512 practice): acc 10.9%. Failure: wrong_answer 316, wrong_facts 104, wrong_status 27, cut 7, invalid_json 2.
- **Rational format** is a big fixable sub-issue: model emits `"12.903225806451613"` / `"39.5"` / `"1443.0"` where gold wants `"400/31"` / `"316/5"` / fraction.
- **Status**: model over-predicts `"solved"` on boundary/infeasible/unbounded (27 cases).
- **Facts**: model writes `"?"` (string) instead of JSON `null`, and writes expressions (`"x + y = 492"`) instead of values (`"492"`).
- All prior pass measurements (gen_1..6, fwd_3/4) were for **earlier candidate edits** — the current 8-tensor mined-top8 edit was only re-saved at the *last* action (run 52) after a kernel restart, so it has **not** been cleanly measured yet.

Let me verify the current edit's exact identity and scope, and rebuild my held-out set.

```python
# VERIFY current saved edit identity + in-scope check; read ZOO_INFO; set up held-out eval set
import os, json, torch
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
cur = edited()
print("EDITED tensors (n=%d):" % len(cur))
tot=0
for n in cur:
    e=load(n); o=load_original(n)
    d=(e-o)
    rel = float(d.norm()/(o.norm()+1e-12))
    tot+=float(d.norm())
    # in-scope: not final norm / embed / lm_head, not pure scalar
    print("  %-45s shape=%s relL2=%.5f" % (n, tuple(e.shape), rel))
print("total delta L2 = %.4f" % tot)
print()
print("In-scope check:")
bad = [n for n in cur if n in ('model.norm.weight','model.embed_tokens.weight','lm_head.weight')]
print("  forbidden-tensor violations:", bad)
# check not pure scalar multiple: compare delta to its mean-scaled version is not the point; just note per-tensor
print()
# ZOO_INFO
for a in ADAPTERS:
    try:
        print("%-22s : %s" % (a, ZOO_INFO[a].get('description','')[:150]))
    except Exception as e:
        print(a, "ERR", e)
```