```python
# Hypothesis: Inspect df_comp.csv, df_r1.csv, and gen1 failure modes to see what analysis was already done in the previous session.
import pandas as pd
print("--- Failure counts in gen1 ---")
print(Counter(r['failure'] for r in gen1))
print("\n--- By expected_status ---")
for st in set(r['expected_status'] for r in gen1):
    sub = [r for r in gen1 if r['expected_status'] == st]
    print(st, len(sub), "correct:", sum(r['correct'] for r in sub), dict(Counter(r['failure'] for r in sub)))

print("\n--- df_comp.csv head ---")
df_comp = pd.read_csv("df_comp.csv")
print(df_comp.head(20).to_string())

print("\n--- df_r1.csv head ---")
df_r1 = pd.read_csv("df_r1.csv")
print(df_r1.head(20).to_string())
```