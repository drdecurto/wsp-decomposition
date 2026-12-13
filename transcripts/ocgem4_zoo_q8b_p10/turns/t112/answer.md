```python
# Hypothesis: Hold on! Why did `gate_proj` and `up_proj` have larger Frobenius norms than `down_proj` and `o_proj` in the raw LoRA delta?
# Think about the dimensions and the spectral scale of the base weights!
# `gate_proj` and `up_proj` have shape `[12288, 4096]` (output dim 12288, input dim 4096).
# `down_proj` has shape `[4096, 12288]` (output dim 4096, input dim 12288).
# `o_proj` and `q_proj` have shape `[4096, 4096]`.
# `k_proj` and `v_proj` have shape `[1024, 4096]`.
# WAIT A SECOND!
# In LoRA (`scale * B @ A`), `A` is initialized with Kaiming uniform (variance proportional to `1 / in_features`) and `B` is initialized to 0, then updated by AdamW with lr=1e-4 for 1 epoch!
# With AdamW, every parameter element in `B` (shape `[out_features, 16]`) and `A` (shape `[16, in_features]`) receives updates of step size `~ lr` per step!
# Therefore, a matrix with `out_features = 12288` (`gate_proj`, `up_proj`) has `3x` as many rows in `B` as a matrix with `out_features = 4096` (`down_proj`, `q_proj`, `o_proj`), and `12x` as many rows in `B` as `k_proj`/`v_proj` (`out_features = 1024`)!
# AND what matters for the actual effect on the layer's output is NOT `||dW||_F` in isolation, because:
# 1. For `down_proj`, its input is `mlp_act` (dimension 12288), which is multiplied by `d_down` (`[4096, 12288]`) to directly write into the residual stream (`[4096]`)!
# 2. For `gate_proj` and `up_proj`, their output (`[12288]`) is multiplied elementwise (`silu(gate) * up`) and THEN multiplied by `W_down` (`[4096, 12288]`), whose singular values are ~0.5-1.5!
# 3. For `v_proj` (`[1024, 4096]`), its output is repeated 4x across GQA heads (`32 / 8 = 4`) and multiplied by `W_o` (`[4096, 4096]`)!
#
# Let's check the EFFECTIVE norm of each LoRA delta when propagated to the residual stream or relative to the original weight matrix `||dW|| / ||W||`, AND let's check the cosine similarity across random seeds (e.g., `v2_random` vs `v2_random_s1` vs `v2_random_s2`, and `v3_random` vs `v3_mined`) for EVERY module type (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`)!

def trace_inner(B1, A1, B2, A2):
    return float(np.trace((B1.T @ B2) @ (A2 @ A1.T)))

def frob_ba(B, A):
    return float(np.sqrt(max(0.0, trace_inner(B, A, B, A))))

# Let's compute across all 252 tensors the seed-to-seed cosine similarity (reproducibility across seeds!) between:
# Group A: (v2_random, v2_random_s1, v2_random_s2) vs (v2_mined, v2_mined_s1, v2_mined_s2) vs (v3_random, v3_mined)
# If a change in a tensor is just random AdamW noise, its cosine similarity between seed 1 and seed 2 will be near 0!
# If a change in a tensor is a TRUE causal circuit learned reproducibly across independent seeds, its cosine similarity between seeds will be HIGH!

rows_repro = []
for name in adapter_tensors("v3_mined"):
    parts = name.split(".")
    L = int(parts[2])
    mod = parts[3] + "." + parts[4]
    
    # Compare v3_mined vs v3_random
    B3m, A3m, s3m = adapter_factors("v3_mined", name)
    B3r, A3r, s3r = adapter_factors("v3_random", name)
    B3m, A3m = B3m.numpy()*s3m, A3m.numpy()
    B3r, A3r = B3r.numpy()*s3r, A3r.numpy()
    n3m = frob_ba(B3m, A3m)
    n3r = frob_ba(B3r, A3r)
    cos_v3 = trace_inner(B3m, A3m, B3r, A3r) / (n3m * n3r + 1e-12)
    
    # Compare v2_mined_s1 vs v2_mined_s2
    B2s1, A2s1, s2s1 = adapter_factors("v2_mined_s1", name)
    B2s2, A2s2, s2s2 = adapter_factors("v2_mined_s2", name)
    B2s1, A2s1 = B2s1.numpy()*s2s1, A2s1.numpy()
    B2s2, A2s2 = B2s2.numpy()*s2s2, A2s2.numpy()
    n2s1 = frob_ba(B2s1, A2s1)
    n2s2 = frob_ba(B2s2, A2s2)
    cos_v2_seeds = trace_inner(B2s1, A2s1, B2s2, A2s2) / (n2s1 * n2s2 + 1e-12)

    # Compare v4c_8b_s1 vs v4c_8b_s2
    B4s1, A4s1, s4s1 = adapter_factors("v4c_8b_s1", name)
    B4s2, A4s2, s4s2 = adapter_factors("v4c_8b_s2", name)
    B4s1, A4s1 = B4s1.numpy()*s4s1, A4s1.numpy()
    B4s2, A4s2 = B4s2.numpy()*s4s2, A4s2.numpy()
    n4s1 = frob_ba(B4s1, A4s1)
    n4s2 = frob_ba(B4s2, A4s2)
    cos_v4_seeds = trace_inner(B4s1, A4s1, B4s2, A4s2) / (n4s1 * n4s2 + 1e-12)
    
    rows_repro.append({
        "name": name, "L": L, "mod": mod,
        "n3m": round(n3m, 4),
        "cos_v3": round(cos_v3, 4),
        "cos_v2_s12": round(cos_v2_seeds, 4),
        "cos_v4_s12": round(cos_v4_seeds, 4),
    })

df_repro = pd.DataFrame(rows_repro)
print("Mean seed-to-seed cosine by module type:")
print(df_repro.groupby("mod")[["n3m", "cos_v3", "cos_v2_s12", "cos_v4_s12"]].mean().to_string())
print("\nTop 25 individual tensors by cos_v2_s12 (pure seed reproducibility):")
print(df_repro.sort_values("cos_v2_s12", ascending=False).head(25).to_string(index=False))
```