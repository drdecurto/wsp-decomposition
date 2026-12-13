

```python
# Check holdout sets, fwd_3/fwd_4 contents (localization evidence), and practice stats
import json, os
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
for f in ["holdout1_ids.json","holdout1_groups.json","diag1_ids.json","both1_ids.json","sweep1_ids.json","sweep2_ids.json","sweep3_ids.json","tf_items.json","tf_items2.json"]:
    p=os.path.join(WORK,f)
    if os.path.exists(p):
        d=json.load(open(p))
        print(f, type(d).__name__, "n=", len(d) if hasattr(d,'__len__') else '')

print("\n--- fwd_3 dir ---")
for f in os.listdir(os.path.join(WORK,"fwd_3")):
    print(" ", f)
print("--- fwd_4 dir ---")
for f in os.listdir(os.path.join(WORK,"fwd_4")):
    print(" ", f)

# read meta.json of fwd_3 and fwd_4
for d in ["fwd_3","fwd_4"]:
    p=os.path.join(WORK,d,"meta.json")
    if os.path.exists(p):
        m=json.load(open(p))
        print(d,"meta:", str(m)[:600])
```