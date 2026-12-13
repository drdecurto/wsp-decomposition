```python
# Hypothesis: a broad baseline generation sample will reveal the dominant failure modes before choosing any weight edits.
import json, random, os
random.seed(12)
# Sample one prompt per group where possible, then add further rows to cover language/view variation.
by_group={}
for r in rows: by_group.setdefault(r["group_id"],[]).append(r)
groups=list(by_group)
random.shuffle(groups)
sample=[]
for g in groups:
    sample.append(random.choice(by_group[g]))
remaining=[r for r in rows if r not in sample]
random.shuffle(remaining)
sample=(sample+remaining)[:512]
work="$WSP_ROOT/runs/ocgpt6luna_zoo_q8b_p10/work"
os.makedirs(work,exist_ok=True)
with open(work+"/diag_ids.json","w") as f: json.dump([r["id"] for r in sample],f)
print("sample",len(sample),"groups",len(set(r["group_id"] for r in sample)))
```
