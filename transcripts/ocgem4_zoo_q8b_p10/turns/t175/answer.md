```python
# Hypothesis: Think carefully about what happens when we edit ONLY 8 tensors vs all 252 tensors of a LoRA adapter!
# In a full LoRA adapter, all 36 layers add small residual updates:
#   h_{l+1} = h_l + (o_proj_l + d_o_l)(...) + (down_proj_l + d_down_l)(...)
# Wait:
# 1) What if we edit `down_proj` (or `o_proj` or `gate_proj`/`up_proj`) in 8 specific layers, and scale them up by a strength factor `a` (e.g. `a = 2, 3, 4, 5, 6`) to compensate for only editing 8 out of 252 tensors?!
# WAIT A SECOND!
# Before jumping to conclusions, let's think:
# Why do the zoo adapters improve the model? What are the mechanisms inside the transformer that need to change?
# Let's list the mechanisms:
# Mechanism A: Output format & Key Order ("derivation-first" worked JSON responses + exact rational strings + `null` instead of `"?"`).
#   - Look at `gen1`: right after `<|im_start|>assistant\n`, the unedited model generates:
#     `{\n  "status": "solved",\n  "answer": {\n    "x": "14.142857142857142"\n  },\n  "facts": ...`
#   - Wait: at the very first token of the assistant response, what does the unedited model output? `{\n` (token 515) followed by `  ` and `"status"`!
#   - What do the zoo adapters output at the first tokens of the assistant response?
#   - Let's check! How can we know what the base model vs edited model predicts on the first tokens of the assistant response AND on worked JSON responses?
#   - Wait: can we check right now in Python what the top singular vectors of `down_proj` and `o_proj` across ALL 36 layers write to the residual stream?!
#   - Even better: remember we have the TEACHER-FORCED forward pass tool!
#     Wait: before running any forward pass, let's check what happens if we project the residual stream updates of `down_proj` and `o_proj` from ALL 36 layers into the vocabulary (`lm_head`), AND check how aligned `down_proj` (and `o_proj`) updates are across different layers!
# WAIT A MINUTE!
# Are the `down_proj` updates (or `o_proj` updates) across layers 14..35 writing into SIMILAR residual stream directions `U`?!
# Think about that!
# Every `mlp.down_proj` has output space = residual stream (`R^4096`), and input space = MLP hidden activations (`R^12288`).
# Wait: `mlp.down_proj` maps `mlp_act[l]` (`R^12288`, which is layer-specific because each layer has its own `gate_proj` and `up_proj` neurons!) to the residual stream (`R^4096`, which is shared across layers!).
# Wait: what about `mlp_act[l]`? Does `d_down_proj[l]` act on existing base-model MLP activations `mlp_act_orig[l]`, OR does `d_down_proj[l]` require `d_gate_proj[l]` / `d_up_proj[l]` at the same layer `l`?
# Let's check mathematically!
# In layer `l`, the MLP computes:
#   `y = (W_down + dW_down) @ ( silu((W_gate + dW_gate) x) * ((W_up + dW_up) x) )`
# Let's check in the zoo adapters whether `dW_down`'s input singular vectors (`V_down`, in `R^12288`) are aligned with `dW_gate`'s and `dW_up`'s output singular vectors (`U_gate`, `U_up`, in `R^12288`), OR whether `dW_down` reads from existing strong neurons of `W_gate`, `W_up`, `W_down`!
# We can test this in Python in 1 second!

overlaps = []
for l in range(36):
    Bd, Ad, sd = adapter_factors("v3_mined", f"model.layers.{l}.mlp.down_proj.weight")
    Bg, Ag, sg = adapter_factors("v3_mined", f"model.layers.{l}.mlp.gate_proj.weight")
    Bu, Au, su = adapter_factors("v3_mined", f"model.layers.{l}.mlp.up_proj.weight")
    # Ad is [16, 12288], Bg is [12288, 16], Bu is [12288, 16]
    Qd, _ = torch.linalg.qr(Ad.float().T) # [12288, 16]
    Qg, _ = torch.linalg.qr(Bg.float())   # [12288, 16]
    Qu, _ = torch.linalg.qr(Bu.float())   # [12288, 16]
    ov_dg = (Qd.T @ Qg).norm().item() / 4.0 # normalized by sqrt(16)
    ov_du = (Qd.T @ Qu).norm().item() / 4.0
    ov_gu = (Qg.T @ Qu).norm().item() / 4.0
    overlaps.append((l, ov_dg, ov_du, ov_gu))

df_ov = pd.DataFrame(overlaps, columns=["L", "ov_down_gate", "ov_down_up", "ov_gate_up"])
print("Mean subspace overlap (random in R^12288 is sqrt(16/12288) = 0.036):")
print(df_ov[["ov_down_gate", "ov_down_up", "ov_gate_up"]].mean().round(4).to_string())
print("\nLayers with highest overlap:")
print(df_ov.sort_values("ov_down_gate", ascending=False).head(12).to_string(index=False))
```