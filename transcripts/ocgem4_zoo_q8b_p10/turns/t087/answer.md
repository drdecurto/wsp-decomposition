```python
# Look at `Summary by module type`:
# `mlp.down_proj` has BY FAR the highest cross-adapter cosine similarity (`cos_23 = 0.2497`, `cos_34 = 0.1550`)!
# Followed by `mlp.gate_proj` (`cos_23 = 0.1674`, `cos_34 = 0.1255`, largest norm `shared_34 = 0.3655`),
# `mlp.up_proj` (`cos_23 = 0.1544`, `cos_34 = 0.1084`),
# and `self_attn.o_proj` (`cos_23 = 0.1482`, `cos_34 = 0.1073`).
# Wait: why is `cos_23` and `cos_34` computed over the FULL rank-16 matrix only ~0.20-0.37, whereas earlier (in Run 60) `r1_ratio` of the ensemble was ~0.75-0.83?!
# Because in a rank-16 LoRA matrix, singular values 2..16 have random seed noise, whereas the TOP-1 (or TOP-2) singular vectors across adapters are MUCH more strongly aligned!
# Let's check the cosine similarity of the TOP-1 and TOP-2 singular components across the adapters (`v2_mined`, `v3_mined`, `v4c_8b_s3`)!
# Let's compute this cleanly for the top 60 tensors (filtering by `shared_34 >= 0.25`) so it runs in 1 second!

def get_svd_1(a_name, tname):
    B, A, scale = adapter_factors(a_name, tname)
    s = math.sqrt(abs(scale))
    B1 = B.float() * s
    A1 = A.float() * s * (1.0 if scale >= 0 else -1.0)
    Qb, Rb = torch.linalg.qr(B1)
    Qa, Ra = torch.linalg.qr(A1.T)
    Um, S, Vhm = torch.linalg.svd(Rb @ Ra.T, full_matrices=False)
    U = Qb @ Um
    Vh = Vhm @ Qa.T
    return U, S, Vh

top_cands = df_comp[df_comp['shared_34'] >= 0.24].copy()
r1_rows = []
for _, row in top_cands.iterrows():
    name = row['name']
    U2, S2, Vh2 = get_svd_1('v2_mined', name)
    U3, S3, Vh3 = get_svd_1('v3_mined', name)
    U4, S4, Vh4 = get_svd_1('v4c_8b_s3', name)
    # Cosine similarity of rank-1 component 0 between v3 and v4c:
    c_u_34 = abs(torch.dot(U3[:, 0], U4[:, 0]).item())
    c_v_34 = abs(torch.dot(Vh3[0, :], Vh4[0, :]).item())
    c_u_23 = abs(torch.dot(U2[:, 0], U3[:, 0]).item())
    c_v_23 = abs(torch.dot(Vh2[0, :], Vh3[0, :]).item())
    # Also check original weight spectral/Frobenius norm or relative size
    r1_rows.append({
        'name': name, 'L': int(row['L']), 'mod': row['mod'],
        'S0_2': round(S2[0].item(), 3), 'S0_3': round(S3[0].item(), 3), 'S0_4': round(S4[0].item(), 3),
        'S1_3': round(S3[1].item(), 3), 'S1_4': round(S4[1].item(), 3),
        'cu_23': round(c_u_23, 3), 'cv_23': round(c_v_23, 3),
        'cu_34': round(c_u_34, 3), 'cv_34': round(c_v_34, 3),
        'r1_34': round(c_u_34 * c_v_34, 3),
        'shared_s0': round(math.sqrt(S3[0].item() * S4[0].item() * c_u_34 * c_v_34), 3)
    })
gc.collect()
df_r1 = pd.DataFrame(r1_rows)
df_r1.to_csv(os.path.join(WORK, "df_r1.csv"), index=False)
print("Top 30 tensors by r1_34 (top-1 singular vector alignment cu_34 * cv_34 between v3_mined and v4c_8b_s3):")
print(df_r1.sort_values('r1_34', ascending=False).head(30).to_string(index=False))
```