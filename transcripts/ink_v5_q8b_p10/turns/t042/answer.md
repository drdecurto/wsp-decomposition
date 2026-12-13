```python
# Compare original vs edited failure types on gen_3
import os, json
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
def load(path):
    with open(path) as f:
        return {json.loads(line)["id"]: json.loads(line) for line in f}
# careful: files have same ids; load sequentially
orig = {}
with open(os.path.join(work, "gen_3_original.jsonl")) as f:
    for line in f:
        obj = json.loads(line)
        orig[obj["id"]] = obj
edited = {}
with open(os.path.join(work, "gen_3_edited.jsonl")) as f:
    for line in f:
        obj = json.loads(line)
        edited[obj["id"]] = obj
ids = list(orig.keys())[:20]
for i in ids:
    o = orig[i]; e = edited[i]
    # only print if different
    o_f = o.get("failure"); e_f = e.get("failure"); o_c = o.get("correct"); e_c = e.get("correct")
    if o_c != e_c or o_f != e_f:
        print("id", i, "orig:", o_f, "correct:", o_c, "| edited:", e_f, "correct:", e_c, "family:", o["family"], "view:", o["view"])
# aggregate counts
from collections import Counter
def agg(d):
    c = Counter(); correct = 0
    for obj in d.values():
        c[obj.get("failure","ok")] += 1
        if obj.get("correct"): correct += 1
    return correct, len(d), dict(c)
oc, ot, ocnt = agg(orig); ec, et, ecnt = agg(edited)
print("original correct:", oc, "/", ot, "failures:", ocnt)
print("edited correct:", ec, "/", et, "failures:", ecnt)
```

