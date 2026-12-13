```python
# Hypothesis: use nested WORK path to recover partition/scalars and decide held-out confirm set.
import json
WORK2 = "$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/runs/ocqwen38max_zoo_q8b_p10/work"
part = json.load(open(f"{WORK2}/group_partition.json"))
confirm = json.load(open(f"{WORK2}/confirm_ids.json"))
sweep = json.load(open(f"{WORK2}/sweep_ids_dev.json"))
diag = json.load(open(f"{WORK2}/diag_ids.json"))
print("partition keys:", list(part.keys()))
for k,v in part.items():
    print(k, len(v) if isinstance(v,list) else type(v))
print("confirm n", len(confirm), "sweep n", len(sweep), "diag n", len(diag))
print("overlap confirm&sweep", len(set(confirm)&set(sweep)))
print("overlap diag&sweep", len(set(diag)&set(sweep)))
print("overlap diag&confirm", len(set(diag)&set(confirm)))

scalars = json.load(open(f"{WORK2}/consensus_svd_scalars.json"))
print("\nscalars keys/type:", type(scalars))
if isinstance(scalars, dict):
    print(list(scalars.keys())[:20])
    print(json.dumps(scalars, indent=1)[:3500])
elif isinstance(scalars, list):
    print(len(scalars))
    print(json.dumps(scalars[:10], indent=1)[:2000])
```