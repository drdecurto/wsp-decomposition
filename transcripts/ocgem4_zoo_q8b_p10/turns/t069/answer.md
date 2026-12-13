```python
# Re-initialize helper data structures after kernel restart and inspect gen_1 vs gold_response
import json, os, math
import numpy as np
import pandas as pd
import torch
from collections import Counter, defaultdict

with open(os.path.join(WORK, "gen_1.jsonl")) as f:
    gen1 = [json.loads(line) for line in f]

with open(os.path.join(WORK, "dev_512.json")) as f:
    dev_ids = json.load(f)
with open(os.path.join(WORK, "val_512.json")) as f:
    val_ids = json.load(f)
with open(os.path.join(WORK, "sweep_128.json")) as f:
    swp_ids = json.load(f)

needed_ids = set(dev_ids) | set(val_ids) | set(swp_ids)
practice_map = {}
with open(os.path.join(PRACTICE, "practice.jsonl")) as f:
    for line in f:
        r = json.loads(line)
        if r['id'] in needed_ids:
            practice_map[r['id']] = r

for i in range(6):
    g = gen1[i]
    ex_row = practice_map.get(g['id'])
    print(f"=== Example {i} ({g['id']}, view={g['view']}, lang={g['language']}, correct={g['correct']}, fail={g.get('failure')}) ===")
    print("GEN :", g['text'][:280].replace('\n', ' '))
    if ex_row:
        print("GOLD:", ex_row['gold_response'][:280].replace('\n', ' '))
```