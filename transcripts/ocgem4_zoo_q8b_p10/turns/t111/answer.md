```python
# Hypothesis: Look at df_r1 sorted by shared_s0 (or r1_34, or cu_23 * cv_23 * S0_3)!
# Wait: why did the previous session compute `df_r1`?
# Let's print the top 35 rows of `df_r1` sorted by `shared_s0` and by `S0_3`!
print("=== df_r1 top 30 by shared_s0 ===")
print(df_r1.sort_values("shared_s0", ascending=False).head(30).to_string(index=False))
```