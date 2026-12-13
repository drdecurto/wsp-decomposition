```python
# Hypothesis: Look at how gate_proj, up_proj, and down_proj in each layer L0..35 actually change the MLP output!
# Remember from runs 1-30 we computed y0, yg, yu, yd on random/typical inputs x! Let's inspect the variables from runs 1-30 (`c_gd`, `c_ud`, `c_gu`, `best_cos`, etc.) or run a clean SwiGLU perturbation analysis across all 36 layers to see which tensors produce the largest actual change in the residual stream!

mlp_impact = []
torch.manual_seed(42)
# Create a realistic normalized residual stream probe (say 64 random unit vectors scaled by typical RMSNorm output)
# Wait: before MLP in Qwen3-8B, there is post_attention_layernorm! Let's load post_attention_layernorm.weight for each layer!
z = torch.randn(128, 4096)
z = z / z.norm(dim=-1, keepdim=True) * math.sqrt(4096)

for l in range(36):
    ln_w = load_original(f"model.layers.{l}.post_attention_layernorm.weight")
    x_in = z * ln_w.unsqueeze(0) # shape [128, 4096]
    
    # Wait: loading full W_gate, W_up, W_down for all 36 layers takes time (~36 * 3 tensors).
    # Can we estimate the impact directly from consensus_svd norms, or check which layers we already checked in runs 1-30?
    pass

# Let's check what layer l was in globals() from runs 1-30!
print("l in globals:", l)
print("yg norm, yu norm, yd norm:", yg.norm().item(), yu.norm().item(), yd.norm().item())
print("c_gd, c_ud, c_gu:", c_gd, c_ud, c_gu)
```