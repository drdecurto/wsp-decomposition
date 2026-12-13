```python
# Hypothesis: LOOK AT THAT MATRIX (`sim_mat`):
# There are 4 completely independent LoRA initialization seeds across the 13 adapters:
# - Init Group A (seed 42 in v2): `v2_mined`, `v2_random`, `v2_no_counterfactual`, `v2_translated`
# - Init Group B (seed 1 in v2/v4c, and also used in v3_mined & v3_random!): `v2_mined_s1`, `v2_random_s1`, `v3_mined`, `v3_random`, `v4c_8b_s1`
# - Init Group C (seed 2): `v2_mined_s2`, `v2_random_s2`, `v4c_8b_s2`
# - Init Group D (seed 3): `v4c_8b_s3`
#
# WHAT A DISCOVERY!
# Notice why `v3_mined` and `v3_random` had `0.997` cosine of `A` with `v2_mined_s1` and `v2_random_s1`!
# Because `v3_mined` and `v3_random` were initialized with the SAME LoRA init as `s1` (`v2_mined_s1`, `v2_random_s1`, `v4c_8b_s1`)!
# This means:
# 1) Since `v3_mined` and `v2_mined_s1` share the EXACT same LoRA initialization `A_init`, the difference `delta(v3_mined) - delta(v2_mined_s1)` is 100% free of initialization differences and isolates the EXACT causal effect of adding status-diverse training data (`v3` vs `v2`) on the exact same initialization!
# 2) Across the 4 orthogonal initialization groups (Group A: `v2_mined/random`, Group B: `v2_mined_s1/v3_mined/v4c_s1`, Group C: `v2_mined_s2/v4c_s2`, Group D: `v4c_s3`), averaging across all 4 orthogonal initialization groups cancels out the random `A_init` subspace projection noise by `1/sqrt(4) = 0.5x` and extracts the true full-rank / low-rank functional update!
#
# Let's check both of these!
# First, let's compare `v3_mined` vs `v2_mined_s1` (and `v3_random` vs `v2_random_s1`) which share the EXACT SAME initialization `A_init`!
diff_same_init = []
for name in adapter_tensors("v3_mined"):
    parts = name.split(".")
    L = int(parts[2])
    mod = parts[3] + "." + parts[4]
    
    # d1 = v3_mined - v2_mined_s1 (same init!)
    B1, A1 = get_ens_ba({"v3_mined": 1.0, "v2_mined_s1": -1.0}, name)
    # d2 = v3_random - v2_random_s1 (same init!)
    B2, A2 = get_ens_ba({"v3_random": 1.0, "v2_random_s1": -1.0}, name)
    
    n1 = frob_ba(B1, A1)
    n2 = frob_ba(B2, A2)
    ip = trace_inner(B1, A1, B2, A2)
    cos = ip / (n1 * n2 + 1e-12)
    diff_same_init.append({
        "name": name, "L": L, "mod": mod,
        "n_diff_m": round(n1, 4), "n_diff_r": round(n2, 4),
        "cos_diff": round(cos, 4), "shared_diff": round(np.sqrt(max(0, ip)), 4)
    })

df_dsi = pd.DataFrame(diff_same_init)
print("Top 25 tensors where (v3 - v2_s1) is largest and most consistent between mined and random:")
print(df_dsi.sort_values("shared_diff", ascending=False).head(25).to_string(index=False))
```