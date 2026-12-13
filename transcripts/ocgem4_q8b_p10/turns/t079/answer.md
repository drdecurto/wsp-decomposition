```python
# Hypothesis: Reload gen1 and practice_by_id, check if grader code is visible or deduce exact grader rules from gen1.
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

for r in gen1:
    if r["correct"]:
        pred = json.loads(r["response"])
        for k, v in pred["facts"].items():
            if not isinstance(v, (str, type(None))):
                print("Correct with non-str fact:", r["id"], k, type(v), v)
        for k, v in pred["answer"].items():
            if not isinstance(v, str):
                print("Correct with non-str ans:", r["id"], k, type(v), v)

# Check why boundary energy failed on all 8 wrong_facts cases
for r in gen1:
    if r["family"] == "energy" and r["view"] == "boundary":
        p = practice_by_id[r["id"]]
        gold = json.loads(p["gold_response"])
        pred = json.loads(r["response"])
        print(r["correct"], r["failure"], "GOLD facts:", gold["facts"], "PRED facts:", pred["facts"])
```