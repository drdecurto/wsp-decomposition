```python
# Check top tensors by module type (down_proj, o_proj, q_proj, k_proj, v_proj, gate_proj, up_proj)
for mod in df_stats['mod'].unique():
    print(f"\n--- Top 6 for {mod} ---")
    print(df_stats[df_stats['mod'] == mod].sort_values('frob_ens', ascending=False).head(6).to_string(index=False))
```