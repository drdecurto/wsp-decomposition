```python
# Hypothesis: confirm-set sweep will show whether average-adapter edit generalizes; write confirm ids file to top-level work for forward tool.
import json, os
os.chdir("$WSP_ROOT/wsp")
WORKTOP="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
NESTED=WORKTOP+"/runs/ocqwen38max_zoo_q8b_p10/work"
confirm = json.load(open(f"{NESTED}/confirm_ids.json"))
dev = json.load(open(f"{NESTED}/sweep_ids_dev.json"))
print("confirm n", len(confirm), "dev n", len(dev), "overlap", len(set(confirm)&set(dev)))

# ensure all ids exist in practice
found=set()
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        i=json.loads(line)["id"]
        if i in set(confirm): found.add(i)
        if len(found)==len(confirm): break
print("confirm ids found in practice:", len(found))

with open(f"{WORKTOP}/confirm_ids_file.json","w") as f:
    json.dump(confirm, f)
print("written", f"{WORKTOP}/confirm_ids_file.json")

# ZOO_INFO for adapters used
for a in ADAPTERS:
    print("\n", a)
    print(" ", str(ZOO_INFO[a].get("description", ZOO_INFO[a]))[:400])
```