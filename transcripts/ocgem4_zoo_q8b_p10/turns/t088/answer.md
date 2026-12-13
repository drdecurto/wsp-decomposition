```python
# Look at `cu_23` and `cu_34` in that table:
# For `model.layers.35.mlp.down_proj.weight`: `cu_23 = 0.925`, `cu_34 = 0.743`!
# For `model.layers.34.mlp.down_proj.weight`: `cu_23 = 0.924`, `cu_34 = 0.706`!
# For `model.layers.35.self_attn.o_proj.weight`: `cu_23 = 0.910`, `cu_34 = 0.737`!
# For `model.layers.31.mlp.down_proj.weight`: `cu_23 = 0.904`, `cu_34 = 0.717`!
# For `model.layers.30.self_attn.o_proj.weight`: `cu_23 = 0.900`, `cu_34 = 0.781`!
# For `model.layers.30.mlp.down_proj.weight`: `cu_23 = 0.895`, `cu_34 = 0.701`!
# For `model.layers.33.mlp.down_proj.weight`: `cu_23 = 0.895`, `cu_34 = 0.723`!
# For `model.layers.35.mlp.up_proj.weight`: `cu_23 = 0.901`, `cu_34 = 0.665`!
# For `model.layers.34.mlp.up_proj.weight`: `cu_23 = 0.889`, `cu_34 = 0.659`!
# For `model.layers.35.mlp.gate_proj.weight`: `cu_23 = 0.864`, `cu_34 = 0.604`!

# Wait: WHY is `cu_23` (left singular vector cosine similarity in 4,096-dim or 12,288-dim space) OVER 0.90 across independent trainings?!
# In 4,096-dimensional space, random unit vectors have cosine similarity `1/sqrt(4096) = 0.015`!
# A cosine similarity of `0.925` between two independently trained LoRA runs (`v2_mined` and `v3_mined`), and `0.781` between `v3_mined` and `v4c_8b_s3` (which was trained on a 50/25/25 mixture with prose and GSM8K!), means all the fine-tunes are writing into the EXACT SAME 1D/2D directions in the residual stream!

# Let's check what happens when we average across ALL 10 best task adapters (`v2_mined`, `v2_mined_s1`, `v2_mined_s2`, `v2_random`, `v2_random_s1`, `v2_random_s2`, `v3_mined`, `v3_random`, `v4c_8b_s1`, `v4c_8b_s2`, `v4c_8b_s3`)!
# When we average across multiple seeds and training runs, the random seed noise cancels out as `1/sqrt(N)` while the shared causal directions add coherently!
# Let's check the singular value spectrum (`S[0], S[1], S[2], S[3]`) of the consensus ensemble across the top 30 tensors!

ens_all = {
    'v3_mined': 0.20, 'v3_random': 0.10,
    'v2_mined': 0.12, 'v2_mined_s1': 0.08, 'v2_mined_s2': 0.08,
    'v2_random': 0.04, 'v2_random_s1': 0.04, 'v2_random_s2': 0.04,
    'v4c_8b_s1': 0.10, 'v4c_8b_s2': 0.10, 'v4c_8b_s3': 0.10
}

def fast_svd_ens(weights_dict, tname):
    Bs, As = [], []
    for a_name, w in weights_dict.items():
        if w == 0: continue
        B, A, scale = adapter_factors(a_name, tname)
        s = w * scale
        sign = 1.0 if s >= 0 else -1.0
        Bs.append(B.float() * math.sqrt(abs(s)))
        As.append(A.float() * (sign * math.sqrt(abs(s))))
    B_cat = torch.cat(Bs, dim=1)
    A_cat = torch.cat(As, dim=0)
    Qb, Rb = torch.linalg.qr(B_cat)
    Qa, Ra = torch.linalg.qr(A_cat.T)
    Um, S, Vhm = torch.linalg.svd(Rb @ Ra.T, full_matrices=False)
    U = Qb @ Um
    Vh = Vhm @ Qa.T
    return U, S, Vh

spec_rows = []
for name in df_r1.sort_values('r1_34', ascending=False)['name'].head(30):
    U, S, Vh = fast_svd_ens(ens_all, name)
    parts = name.split('.')
    L = int(parts[2])
    mod = '.'.join(parts[3:5])
    tot_e = (S**2).sum().item()
    spec_rows.append({
        'name': name, 'L': L, 'mod': mod,
        'frob': round(math.sqrt(tot_e), 4),
        'S0': round(S[0].item(), 4), 'S1': round(S[1].item(), 4), 'S2': round(S[2].item(), 4), 'S3': round(S[3].item(), 4),
        'r1_e': round((S[0]**2 / tot_e).item(), 3),
        'r2_e': round((S[:2]**2).sum().item() / tot_e, 3),
        'r4_e': round((S[:4]**2).sum().item() / tot_e, 3),
        'r8_e': round((S[:8]**2).sum().item() / tot_e, 3),
    })
gc.collect()
df_spec = pd.DataFrame(spec_rows)
print(df_spec.to_string(index=False))
```