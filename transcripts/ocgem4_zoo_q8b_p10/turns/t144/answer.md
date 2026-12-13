```python
# Hypothesis: Reload libraries and data, then inspect gen1 accuracy and failures by family and view.
import os, json, math, glob
from collections import Counter
import numpy as np
import pandas as pd
import torch

os.chdir(WORK)
with open("gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]

df_g1 = pd.DataFrame(gen1)
print("=== Accuracy by family ===")
print(df_g1.groupby('family')['correct'].agg(['count', 'sum', 'mean']))
print("\n=== Accuracy by view ===")
print(df_g1.groupby('view')['correct'].agg(['count', 'sum', 'mean']))
print("\n=== Failures by family ===")
print(pd.crosstab(df_g1['family'], df_g1['failure'].fillna('CORRECT')))
print("\n=== Failures by view ===")
print(pd.crosstab(df_g1['view'], df_g1['failure'].fillna('CORRECT')))
```