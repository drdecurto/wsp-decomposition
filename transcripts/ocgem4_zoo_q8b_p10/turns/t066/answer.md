```python
# Check df_stats by module type (down_proj, o_proj, v_proj, q_proj, k_proj) and check mlp_impact
for mod_type in ['mlp.down_proj', 'self_attn.o_proj', 'self_attn.v_proj', 'self_attn.q_proj', 'self_attn.k_proj']:
    print(f"\nTop 10 {mod_type}:")
    print(df_stats[df_stats['mod'] == mod_type].sort_values('frob_ens', ascending=False).head(10).to_string())

if 'mlp_impact' in globals():
    print("\nmlp_impact:")
    print(mlp_impact)
```