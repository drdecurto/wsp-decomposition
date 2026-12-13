```python
# Hypothesis: existing fwd_4/fwd_5 labels tell us which answer-prefix positions we can use to localize fraction-vs-decimal formatting without new passes.
import json, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
for fn in ["tf4_labels.json", "tf5_labels.json", "tf4_items.json", "tf5_items.json"]:
    p = os.path.join(work, fn)
    if os.path.exists(p):
        obj = json.load(open(p))
        print(fn, type(obj), len(obj))
        if isinstance(obj, list):
            for i,x in enumerate(obj[:6]):
                print(" ", i, str(x)[:220])
        elif isinstance(obj, dict):
            for k in list(obj)[:5]:
                print(" ", k, str(obj[k])[:220])
```