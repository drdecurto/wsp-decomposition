```python
# Check df_stats, df_diff, layer_effects, mlp_impact, and golds_en
print("df_stats sorted by frob_ens descending (top 25):")
print(df_stats.sort_values("frob_ens", ascending=False).head(25).to_string())

if 'layer_effects' in globals():
    print("\nlayer_effects:")
    print(pd.DataFrame(layer_effects).to_string())
```