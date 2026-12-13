```python
# Look at `u[1]` of `model.layers.35.mlp.down_proj.weight` that we printed in run 67:
# In v2_mined, v3_mined, and v4c_8b_s3:
#   u[1] (+): 'facts', ' facts', ' Facts', '{"', ',{"'
#   u[1] (-): ' status', 'status', 'Status', '\n', ' '
# Wait: `model.layers.35.mlp.down_proj.weight` literally has a rank-1 component (`u[1]`) whose output direction is `lm_head["facts"] + lm_head['{"'] - lm_head["status"] - lm_head["{\n"]`!!
# Let's check this quantitatively across layers and across adapters!
# First, let's compute the SVD of ALL 252 tensors for the consensus ensemble of adapters (using our fast QR-SVD which takes 0.005s per tensor -> 1.2s total for all 252 tensors!).

ens_weights = {'v2_mined': 0.25, 'v3_mined': 0.2, 'v3_random': 0.05, 'v2_mined_s2': 0.15, 'v4c_8b_s2': 0.1, 'v4c_8b_s3': 0.25}
w_v23 = {'v2_mined': 0.35, 'v2_mined_s1': 0.15, 'v2_mined_s2': 0.15, 'v3_mined': 0.25, 'v3_random': 0.10}
w_v4c = {'v4c_8b_s1': 0.33, 'v4c_8b_s2': 0.33, 'v4c_8b_s3': 0.34}

t_names = adapter_tensors(ADAPTERS[0])
stats_rows = []
svd_cache = {}
for name in t_names:
    parts = name.split('.')
    layer = int(parts[2])
    mod = '.'.join(parts[3:5])
    U, S, Vh = fast_svd_ensemble(ens_weights, name)
    _, S23, _ = fast_svd_ensemble(w_v23, name)
    _, S4c, _ = fast_svd_ensemble(w_v4c, name)
    frob = torch.norm(S).item()
    s1 = S[0].item()
    s2 = S[1].item()
    r1_energy = (S[0]**2 / (S**2).sum()).item()
    r2_energy = ((S[:2]**2).sum() / (S**2).sum()).item()
    r4_energy = ((S[:4]**2).sum() / (S**2).sum()).item()
    stats_rows.append({
        'name': name, 'layer': layer, 'mod': mod,
        'frob': frob, 's1': s1, 's2': s2,
        'r1_e': r1_energy, 'r2_e': r2_energy, 'r4_e': r4_energy,
        'frob_23': torch.norm(S23).item(), 'frob_4c': torch.norm(S4c).item()
    })
    if layer >= 15:
        svd_cache[name] = (U[:, :8], S[:8], Vh[:8, :])

df_stats = pd.DataFrame(stats_rows)
print("Computed SVD for all 252 tensors! Top 20 by Frobenius norm:")
print(df_stats.sort_values('frob', ascending=False).head(20).to_string(index=False))
```