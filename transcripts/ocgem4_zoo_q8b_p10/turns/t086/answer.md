```python
# Let's analyze the 13 adapters and the 252 tensors systematically!
# Question 1: Why are there 4 module groups (`mlp.gate_proj`, `mlp.up_proj`, `mlp.down_proj`, `self_attn.o_proj`, plus `q/k/v_proj`)?
# Let's check the aggregate Frobenius norm squared (and consensus norm squared) by module type and by layer!
df_comp = pd.read_csv(os.path.join(WORK, "df_comp.csv"))
print("Summary by module type (mean across 36 layers):")
print(df_comp.groupby('mod')[['n_v2m', 'n_v3m', 'n_v4c', 'cos_23', 'cos_34', 'shared_34']].mean().sort_values('shared_34', ascending=False).to_string())

print("\nSummary by layer (top 18 layers by sum of shared_34^2):")
df_comp['shared_34_sq'] = df_comp['shared_34'] ** 2
layer_sum = df_comp.groupby('L')[['n_v3m', 'n_v4c', 'cos_23', 'cos_34', 'shared_34', 'shared_34_sq']].agg({
    'n_v3m': 'mean', 'n_v4c': 'mean', 'cos_23': 'mean', 'cos_34': 'mean', 'shared_34': 'sum', 'shared_34_sq': 'sum'
}).sort_values('shared_34_sq', ascending=False)
print(layer_sum.head(18).to_string())
```