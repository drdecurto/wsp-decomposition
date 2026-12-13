```python
# Hypothesis: Inspect the existing files in WORK (df_comp.csv, df_r1.csv, gen_1.jsonl, ZOO_INFO, etc.) to reconstruct all earlier analysis.
import pandas as pd

print("ZOO_INFO:")
for k, v in ZOO_INFO.items():
    print(f"  {k}: {v.get('description', v)}")

df_comp = pd.read_csv("df_comp.csv")
print("\ndf_comp shape:", df_comp.shape)
print(df_comp.head(15).to_string())

df_r1 = pd.read_csv("df_r1.csv")
print("\ndf_r1 shape:", df_r1.shape)
print(df_r1.head(15).to_string())
```