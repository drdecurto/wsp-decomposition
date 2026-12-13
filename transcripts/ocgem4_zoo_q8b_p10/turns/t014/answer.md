```python
# Hypothesis: We can compute the exact SVD of the cross-seed consensus delta for any tensor in milliseconds without materializing the full 12288x4096 matrix by stacking B_i (weighted) and A_i and doing QR + small SVD! And we can also inspect what tokens the top singular vectors of the late-layer down_proj / o_proj deltas promote or suppress via lm_head!
import torch, numpy as np

def consensus_svd(name, adapters_weights):
    # adapters_weights: dict of {adapter_name: weight}
    Bs = []
    As = []
    for a, w in adapters_weights.items():
        if w == 0: continue
        B, A, s = adapter_factors(a, name)
        Bs.append(B.float() * (s * w))
        As.append(A.float())
    B_cat = torch.cat(Bs, dim=1) # (out_dim, 16*k)
    A_cat = torch.cat(As, dim=0) # (16*k, in_dim)
    Qb, Rb = torch.linalg.qr(B_cat, mode='reduced')
    Qa, Ra = torch.linalg.qr(A_cat.T, mode='reduced')
    M = Rb @ Ra.T
    U_m, S, Vh_m = torch.linalg.svd(M, full_matrices=False)
    U = Qb @ U_m
    Vh = Vh_m @ Qa.T
    return U, S, Vh

# Let's test this on model.layers.35.mlp.down_proj.weight and model.layers.35.mlp.gate_proj.weight
# using a seed-balanced ensemble of the mined/status-diverse adapters:
# Wait: what are the differences between v2_mined, v3_mined, and v4c?
# Let's check what v3_mined - v2_mined_s1 changes! Because BOTH v3_mined and v2_mined_s1 share Seed 1!
# Wait: look at Python run 11: v3_mined and v2_mined_s1 have A-matrix cosine similarity 0.991!
# Why? Because v3_mined ("status-diverse training data (many more needs_clarification / infeasible / unbounded rows) on top of the v2 recipe; seed 42" - actually initialized with seed 1!) and v2_mined_s1 have the SAME LoRA initialization!
# Let's check which tensors differ most between v3_mined and v2_mined_s1, and between v2_random and v2_translated (which share Seed 42)!
diffs = []
for name in atensors:
    # v3_mined (8) vs v2_mined_s1 (1)
    B8, A8, s8 = adapter_factors('v3_mined', name)
    B1, A1, s1 = adapter_factors('v2_mined_s1', name)
    B8, A8, s8 = B8.float(), A8.float(), float(s8)
    B1, A1, s1 = B1.float(), A1.float(), float(s1)
    n8 = fast_inner(B8, A8, s8, B8, A8, s8)
    n1 = fast_inner(B1, A1, s1, B1, A1, s1)
    in81 = fast_inner(B8, A8, s8, B1, A1, s1)
    diff_v3_v2 = np.sqrt(max(n8 + n1 - 2*in81, 0.0))
    cos_v3_v2 = in81 / (np.sqrt(n8 * n1) + 1e-12)
    
    # v2_random (4) vs v2_translated (7, base view only)
    B4, A4, s4 = adapter_factors('v2_random', name)
    B7, A7, s7 = adapter_factors('v2_translated', name)
    B4, A4, s4 = B4.float(), A4.float(), float(s4)
    B7, A7, s7 = B7.float(), A7.float(), float(s7)
    n4 = fast_inner(B4, A4, s4, B4, A4, s4)
    n7 = fast_inner(B7, A7, s7, B7, A7, s7)
    in47 = fast_inner(B4, A4, s4, B7, A7, s7)
    diff_views = np.sqrt(max(n4 + n7 - 2*in47, 0.0))
    cos_views = in47 / (np.sqrt(n4 * n7) + 1e-12)
    
    diffs.append({
        'name': name,
        'diff_v3_v2': diff_v3_v2,
        'cos_v3_v2': cos_v3_v2,
        'diff_views': diff_views,
        'cos_views': cos_views,
        'norm_v3': np.sqrt(n8),
        'norm_v2': np.sqrt(n1)
    })

df_diffs = pd.DataFrame(diffs)
print("Top 20 tensors with largest difference between v3_mined (status-diverse) and v2_mined_s1:")
print(df_diffs.sort_values('diff_v3_v2', ascending=False).head(20).to_string(index=False))

print("\nTop 20 tensors with largest difference between v2_random (all views) and v2_translated (base view only):")
print(df_diffs.sort_values('diff_views', ascending=False).head(20).to_string(index=False))
```