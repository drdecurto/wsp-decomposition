```python
# Inspect the state of variables from the previous session to catch up quickly
print("ZOO_INFO:", json.dumps(ZOO_INFO, indent=2)[:1500])
print("\nens_weights:", ens_weights)
print("\ncandidate_8:", candidate_8 if 'candidate_8' in globals() else None)
print("\ndf_stats head:\n", df_stats.head(20))
print("\ndf_diff head:\n", df_diff.head(20) if 'df_diff' in globals() else None)
```