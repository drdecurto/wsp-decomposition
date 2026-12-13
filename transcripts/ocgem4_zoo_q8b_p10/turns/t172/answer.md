```python
# Hypothesis: Reload state from disk after kernel restart and write notes.md immediately so state is preserved.
import json, os, glob, math, re
import numpy as np
import pandas as pd
import torch
from collections import Counter, defaultdict
from fractions import Fraction

df_comp = pd.read_csv(f"{WORK}/df_comp.csv")
df_r1 = pd.read_csv(f"{WORK}/df_r1.csv")
with open(f"{WORK}/gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]
with open(f"{PRACTICE}/practice.jsonl") as f:
    gold_map = {}
    for line in f:
        row = json.loads(line)
        gold_map[row["id"]] = row

for col in ["n_v2m", "n_v3m", "n_v4c"]:
    tot_sq = (df_comp[col] ** 2).sum()
    by_m = df_comp.groupby("mod")[col].apply(lambda s: (s**2).sum() / tot_sq * 100)
    print(f"\n{col} (% of total ||dW||_F^2):")
    print(by_m.round(2).to_string())
```