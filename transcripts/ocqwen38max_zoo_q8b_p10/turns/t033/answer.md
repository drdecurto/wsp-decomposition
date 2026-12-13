```python
import os, glob, json

work = "runs/ocqwen38max_zoo_q8b_p10/work"

# Search recursively for generation outputs that may live elsewhere
hits = []
for root in ["runs", "$WSP_ROOT/wsp/runs"]:
    if os.path.exists(root):
        for p in glob.glob(root + "/**/gen_*", recursive=True):
            hits.append(p)
        for p in glob.glob(root + "/**/fwd_*", recursive=True):
            hits.append(p)
print("gen/fwd hits:", hits[:50])

for f in ["diag_meta.json", "group_partition.json", "confirm_ids.json", "sweep_ids_dev.json", "diag_ids.json"]:
    p = os.path.join(work, f)
    if os.path.exists(p):
        obj = json.load(open(p))
        print("\n==", f)
        s = json.dumps(obj)
        if len(s) > 2500:
            # print structure summary
            if isinstance(obj, dict):
                for k, v in obj.items():
                    if isinstance(v, list):
                        print(k, "list len", len(v), str(v[:8])[:200])
                    elif isinstance(v, dict):
                        print(k, "dict keys", list(v.keys())[:20])
                        # print a compact sample
                        ss = json.dumps(v)
                        print("   ", ss[:300])
                    else:
                        print(k, v)
            else:
                print(s[:1500])
        else:
            print(s)
```