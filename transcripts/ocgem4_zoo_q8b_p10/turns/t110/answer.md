```python
# Hypothesis: Inspect df_comp and df_r1 to see what the previous session computed across all 252 tensors.
print("=== df_comp top 25 by shared_34 ===")
print(df_comp.sort_values("shared_34", ascending=False).head(25).to_string(index=False))
print("\n=== df_r1 top 25 ===")
print(df_r1.head(25).to_string(index=False))
```