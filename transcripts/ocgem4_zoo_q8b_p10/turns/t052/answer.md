```python
# Hypothesis: Compare the singular vectors of v23 (pure task JSON, derivation-first) vs v4c (mixture with prose and GSM8K) on L35, L34, L31, L30, L29!
# Why did L35 down_proj have S1=0.217 in the combined ensemble? Because v23 and v4c have DIFFERENT top directions on L35 and L34!
# Let's check the cosine similarity between v23 and v4c top singular vectors across all layers and modules!

w_v23 = {'v2_mined': 0.35, 'v3_mined': 0.35, 'v2_mined_s2': 0.2, 'v3_random': 0.1}
w_v4c = {'v4c_8b_s1': 1/3, 'v4c_8b_s2': 1/3, 'v4c_8b_s3': 1/3}

diff_rows = []
for name in t_names:
    U23, S23, Vh23 = consensus_svd(name, w_v23)
    U4c, S4c, Vh4c = consensus_svd(name, w_v4c)
    if S23[0].item() < 0.25 and S4c[0].item() < 0.25:
        continue
    cos_u = abs((U23[:, 0] @ U4c[:, 0]).item())
    cos_v = abs((Vh23[0, :] @ Vh4c[0, :]).item())
    diff_rows.append({
        'name': name,
        'S0_23': round(S23[0].item(), 3),
        'S1_23': round(S23[1].item(), 3),
        'S0_4c': round(S4c[0].item(), 3),
        'S1_4c': round(S4c[1].item(), 3),
        'cos_u0': round(cos_u, 3),
        'cos_v0': round(cos_v, 3),
    })

df_diff = pd.DataFrame(diff_rows)
print("Tensors with lowest cos_u0 or cos_v0 between v23 and v4c (among large tensors):")
print(df_diff.sort_values('cos_u0').head(25).to_string(index=False))
```