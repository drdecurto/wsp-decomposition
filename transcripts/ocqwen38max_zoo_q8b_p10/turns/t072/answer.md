```python
# Hypothesis: cwd changed; use absolute paths to recover partition/scalars.
import json, os
os.chdir("$WSP_ROOT/wsp")
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"

confirm = json.load(open(f"{work}/confirm_ids.json"))
sweep = json.load(open(f"{work}/sweep_ids_dev.json"))
part = json.load(open(f"{work}/group_partition.json"))
diag = json.load(open(f"{work}/diag_ids.json"))
print("confirm n", len(confirm), "sweep n", len(sweep), "diag n", len(diag))
print("overlap confirm&sweep", len(set(confirm)&set(sweep)))
print("partition keys", list(part.keys())[:20])
for k,v in part.items():
    if isinstance(v,list): print(k, len(v), v[:5])

scalars = json.load(open(f"{work}/consensus_svd_scalars.json"))
print("\nscalars type", type(scalars))
print(json.dumps(scalars)[:3000])
```