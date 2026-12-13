```python
# Hypothesis: Look at that result:
# `mlp.down_proj` has BY FAR the highest seed-to-seed cosine similarity (`cos_v2_s12 = 0.265`, `cos_v4_s12 = 0.295`), AND look at the top individual tensors by seed-to-seed reproducibility:
# - `model.layers.17.mlp.down_proj.weight` (0.394)
# - `model.layers.31.mlp.down_proj.weight` (0.375)
# - `model.layers.18.mlp.down_proj.weight` (0.353)
# - `model.layers.14.mlp.down_proj.weight` (0.349)
# - `model.layers.15.mlp.down_proj.weight` (0.346)
# - `model.layers.35.mlp.down_proj.weight` (0.345, and 0.432 in v4c!)
# - `model.layers.30.mlp.down_proj.weight` (0.323)
# - `model.layers.34.mlp.up_proj.weight` (0.314)
# - `model.layers.35.self_attn.o_proj.weight` (0.311)
# - `model.layers.34.mlp.down_proj.weight` (0.300)
# - `model.layers.35.mlp.gate_proj.weight` (0.299)
# - `model.layers.33.mlp.down_proj.weight` (0.298)
# - `model.layers.22.mlp.down_proj.weight` (0.297)
# - `model.layers.22.mlp.gate_proj.weight` (0.295)
# - `model.layers.30.self_attn.o_proj.weight` (0.291)
# - `model.layers.35.mlp.up_proj.weight` (0.285)
#
# Wait: why did `v3_mined` vs `v3_random` have `cos_v3 ~ 0.88` while `v2_mined_s1` vs `v2_mined_s2` had `0.265`?
# Because `v3_mined` and `v3_random` both used `seed 42`! In LoRA, `A` is randomly initialized using the seed! When two runs share `seed 42` (`v2_random`, `v2_mined`, `v2_translated`, `v2_no_counterfactual`, `v3_random`, `v3_mined`), they start from the EXACT SAME random initialization of `A`!
# THAT'S A HUGE INSIGHT!
# Let's verify this! In LoRA, `A` is initialized from a random Gaussian/uniform matrix determined by `seed`!
# When two adapters share `seed 42`, `A` starts at the exact same random matrix `A_init(seed=42)`, so comparing two `seed 42` adapters includes the shared random projection subspace of `A_init(seed=42)`!
# Whereas comparing across DIFFERENT seeds (`seed 42` vs `seed 1` vs `seed 2` vs `seed 3`) eliminates the initialization artifact and reveals the TRUE, initialization-independent causal update `dW = scale * B @ A`!

# Let's verify that `seed 42`, `seed 1`, `seed 2`, `seed 3` have orthogonal initial `A` matrices, so the inner product `trace(dW_seedA^T dW_seedB)` across different seeds measures the 100% genuine, seed-invariant functional weight change!
for a1, a2 in [("v2_mined", "v2_mined_s1"), ("v2_mined", "v3_mined"), ("v2_random_s1", "v2_mined_s1"), ("v2_mined_s1", "v4c_8b_s1"), ("v3_mined", "v4c_8b_s2")]:
    B1, A1, s1 = adapter_factors(a1, "model.layers.0.self_attn.q_proj.weight")
    B2, A2, s2 = adapter_factors(a2, "model.layers.0.self_attn.q_proj.weight")
    cos_A = np.trace(A1.numpy() @ A2.numpy().T) / (np.linalg.norm(A1.numpy()) * np.linalg.norm(A2.numpy()))
    print(f"Cosine of A in L0.q_proj between {a1:14s} and {a2:14s}: {cos_A:.4f}")
```