```python
# Hypothesis: Check the highest S0 and cos_u0 between v23 and v4c across layers 20..35 to see where all adapters agree vs where v23 has a special rank-2 structure!
print(df_diff[df_diff['name'].str.contains('layers.(2[4-9]|3[0-5])\\.')].sort_values('S0_23', ascending=False).head(30).to_string(index=False))
```