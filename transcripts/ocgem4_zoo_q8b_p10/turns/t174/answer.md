```python
# Hypothesis: Understand how a LoRA change on all 252 tensors works when we can only edit 8 tensors!
# Wait: think carefully about the architecture of Qwen3-8B and how LoRA works vs editing 8 tensors:
# In LoRA, EVERY matrix has lr=1e-4 and rank=16.
# Why did `gate_proj` and `up_proj` have larger Frobenius norm `||dW||_F` than `down_proj` or `v_proj`?
# Simply because `gate_proj` and `up_proj` have shape `(12288, 4096)` (output dim 12,288), whereas `down_proj` has shape `(4096, 12288)` (output dim 4,096), `q_proj`/`o_proj` have shape `(4096, 4096)`, and `k_proj`/`v_proj` have shape `(1024, 4096)`!
# With AdamW at lr=1e-4 on `B` (zero-init, shape `d_out x 16`) and `A` (Kaiming-init, shape `16 x d_in`), the first-order update to `B` has entrywise step size ~ lr, so `||dB||_F` scales with `sqrt(d_out)`!
# Let's verify this! `sqrt(12288 / 4096) = sqrt(3) = 1.732`!
# Look at the mean norms in `df_comp`:
# - `gate_proj`: 0.953, `up_proj`: 0.898
# - `down_proj`: 0.564 -> `0.564 * sqrt(3) = 0.977`!!
# - `o_proj`: 0.496, `q_proj`: 0.457
# - `v_proj`: 0.228, `k_proj`: 0.211 -> `0.228 * sqrt(4) = 0.456`!!
# WHOA! That's a critical insight!
# The raw Frobenius norm `||dW||_F` in `df_comp` is larger for `gate_proj` and `up_proj` ONLY because `d_out = 12288` is 3x larger than `4096` (and 12x larger than `k_proj`/`v_proj` where `d_out = 1024`)!
# When we divide `||dW||_F` by `sqrt(d_out)` (or by `||W||_F`), what are the ACTUAL most strongly trained and most consistent tensors across the network?!
# Let's compute this right now across all 252 tensors and all 13 adapters!

d_out_map = {
    "mlp.gate_proj": 12288,
    "mlp.up_proj": 12288,
    "mlp.down_proj": 4096,
    "self_attn.q_proj": 4096,
    "self_attn.o_proj": 4096,
    "self_attn.k_proj": 1024,
    "self_attn.v_proj": 1024,
}

df_comp["d_out"] = df_comp["mod"].map(d_out_map)
df_comp["norm_adj_v3m"] = df_comp["n_v3m"] / np.sqrt(df_comp["d_out"] / 4096.0)
df_comp["norm_adj_v4c"] = df_comp["n_v4c"] / np.sqrt(df_comp["d_out"] / 4096.0)
df_comp["shared_adj"] = df_comp["shared_34"] / np.sqrt(df_comp["d_out"] / 4096.0)

print("Mean adjusted norms and cosines by module type:")
print(df_comp.groupby("mod")[["norm_adj_v3m", "norm_adj_v4c", "cos_23", "cos_34", "shared_adj"]].mean().round(4).to_string())

print("\nTop 30 tensors by shared_adj (dimension-adjusted shared signal between v3_mined and v4c):")
print(df_comp.sort_values("shared_adj", ascending=False)[["name", "L", "mod", "norm_adj_v3m", "norm_adj_v4c", "cos_23", "cos_34", "shared_adj"]].head(30).to_string(index=False))
```