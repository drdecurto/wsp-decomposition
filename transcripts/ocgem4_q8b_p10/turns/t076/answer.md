```python
# Hypothesis: Reload data and inspect family structure across practice.jsonl.
import json, os, math
import numpy as np
import torch
from collections import Counter, defaultdict
from fractions import Fraction

with open("gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]

practice_by_id = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        row = json.loads(line)
        practice_by_id[row["id"]] = row

fam_summary = defaultdict(lambda: {"statuses": Counter(), "views_status": defaultdict(Counter), "facts_keys": set(), "ans_keys": set()})
for pid, row in practice_by_id.items():
    fam = row["family"]
    vw = row["view"]
    gold = json.loads(row["gold_response"])
    st = gold["status"]
    fam_summary[fam]["statuses"][st] += 1
    fam_summary[fam]["views_status"][vw][st] += 1
    fam_summary[fam]["facts_keys"].add(tuple(sorted(gold["facts"].keys())))
    if st == "solved":
        fam_summary[fam]["ans_keys"].add(tuple(sorted(gold["answer"].keys())))

for fam, info in sorted(fam_summary.items()):
    print(f"=== {fam} ===")
    print("  facts_keys:", info["facts_keys"])
    print("  ans_keys  :", info["ans_keys"])
    print("  statuses  :", dict(info["statuses"]))
    print("  boundary  :", dict(info["views_status"]["boundary"]))
```