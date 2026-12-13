```python
# Hypothesis: Reload essential variables after kernel restart and inspect df_comp for down_proj and o_proj.
import os, json, math, glob
from collections import Counter
import numpy as np
import pandas as pd
import torch

os.chdir(WORK)
df_comp = pd.read_csv("df_comp.csv")
df_r1 = pd.read_csv("df_r1.csv")
with open("gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]
with open("dev_512.json") as f:
    dev_512 = json.load(f)
with open("val_512.json") as f:
    val_512 = json.load(f)
with open("sweep_128.json") as f:
    sweep_128 = json.load(f)

print("Top 15 down_proj by shared_34:")
print(df_comp[df_comp['mod'] == 'mlp.down_proj'].sort_values('shared_34', ascending=False).head(15).to_string(index=False))

print("\nTop 15 o_proj by shared_34:")
print(df_comp[df_comp['mod'] == 'self_attn.o_proj'].sort_values('shared_34', ascending=False).head(15).to_string(index=False))
```