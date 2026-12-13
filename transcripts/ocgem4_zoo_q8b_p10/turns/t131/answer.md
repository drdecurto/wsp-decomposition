```python
# Hypothesis: Project the top singular vectors of the zoo adapters' down_proj and o_proj (which write directly to the residual stream) onto W_lm * W_norm to see what tokens they promote/suppress!
W_lm_eff = W_lm * W_norm.unsqueeze(0) # [151936, 4096]

# Let's check the norms and cosine similarities of o_proj and down_proj across all layers in df_comp
print("Top 15 down_proj by shared_34:")
print(df_comp[df_comp['mod'] == 'mlp.down_proj'].sort_values('shared_34', ascending=False).head(15).to_string(index=False))

print("\nTop 15 o_proj by shared_34:")
print(df_comp[df_comp['mod'] == 'self_attn.o_proj'].sort_values('shared_34', ascending=False).head(15).to_string(index=False))
```