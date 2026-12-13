```python
# Summarize the norm and spectrum of adapter deltas across all layers and modules
# to understand what we found in runs 1-30 and what candidate_8 is based on.
t_names = adapter_tensors(ADAPTERS[0])
print(f"Total adapter tensors: {len(t_names)}")

# Let's compute the Frobenius norm of the ensemble delta and individual adapter deltas per tensor
stats_list = []
for name in t_names:
    U, S, Vh = consensus_svd(name, ens_weights)
    frob_ens = torch.linalg.norm(S).item()
    s1 = S[0].item()
    s2 = S[:2].norm().item()
    s4 = S[:4].norm().item()
    s8 = S[:8].norm().item()
    # Also separate v23 vs v4c
    w_v23 = {'v2_mined': 0.35, 'v3_mined': 0.35, 'v2_mined_s2': 0.2, 'v3_random': 0.1}
    w_v4c = {'v4c_8b_s1': 1/3, 'v4c_8b_s2': 1/3, 'v4c_8b_s3': 1/3}
    _, S_23, _ = consensus_svd(name, w_v23)
    _, S_4c, _ = consensus_svd(name, w_v4c)
    stats_list.append({
        'name': name,
        'layer': int(name.split('.')[2]),
        'mod': '.'.join(name.split('.')[3:5]),
        'frob_ens': frob_ens,
        's1': s1,
        'r1_ratio': (s1 / frob_ens)**2 if frob_ens > 0 else 0,
        'r4_ratio': (s4 / frob_ens)**2 if frob_ens > 0 else 0,
        'frob_23': S_23.norm().item(),
        'frob_4c': S_4c.norm().item(),
    })

df_stats = pd.DataFrame(stats_list)
print("Top 20 tensors by frob_ens:")
print(df_stats.sort_values('frob_ens', ascending=False).head(20).to_string(index=False))
```