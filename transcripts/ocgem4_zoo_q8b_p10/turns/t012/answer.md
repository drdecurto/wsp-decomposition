```python
# Hypothesis: Computing the cross-seed cosine similarity (between adapters with completely independent random A-matrix initializations: Seed 42, Seed 1, Seed 2, Seed 3) for every one of the 252 tensors will pinpoint the exact tensors where gradient descent converged to the SAME low-rank directions regardless of random initialization!
import numpy as np, pandas as pd

# Seed groups:
# G42 = [0, 3, 4, 7] ('v2_mined', 'v2_no_counterfactual', 'v2_random', 'v2_translated')
# G1  = [1, 5, 8, 9, 10] ('v2_mined_s1', 'v2_random_s1', 'v3_mined', 'v3_random', 'v4c_8b_s1')
# G2  = [2, 6, 11] ('v2_mined_s2', 'v2_random_s2', 'v4c_8b_s2')
# G3  = [12] ('v4c_8b_s3')

seed_of = {
    0: 42, 3: 42, 4: 42, 7: 42,
    1: 1, 5: 1, 8: 1, 9: 1, 10: 1,
    2: 2, 6: 2, 11: 2,
    12: 3
}

cross_seed_pairs = [(i, j) for i in range(K) for j in range(i+1, K) if seed_of[i] != seed_of[j]]
# Also specifically look at cross-seed pairs of the full-curriculum models:
# e.g., v2_mined (0, s42), v2_mined_s1 (1, s1), v2_mined_s2 (2, s2), v3_mined (8, s1), v4c_8b_s1 (10, s1), v4c_8b_s2 (11, s2), v4c_8b_s3 (12, s3)
rep_indices = [0, 1, 2, 12] # v2_mined (s42), v2_mined_s1 (s1), v2_mined_s2 (s2), v4c_8b_s3 (s3) - 4 completely orthogonal random seeds!
v4c_indices = [10, 11, 12] # v4c seeds 1, 2, 3
v2m_indices = [0, 1, 2] # v2_mined seeds 42, 1, 2

cross_results = []
for name in atensors:
    factors = [(B.float(), A.float(), float(s)) for B, A, s in [adapter_factors(a, name) for a in ADAPTERS]]
    gram = np.zeros((K, K))
    for i in range(K):
        for j in range(i, K):
            val = fast_inner(*factors[i], *factors[j])
            gram[i, j] = gram[j, i] = val
    norms_vec = np.sqrt(np.maximum(np.diag(gram), 1e-12))
    cos_mat = gram / np.outer(norms_vec, norms_vec)
    
    cs_all = np.mean([cos_mat[i, j] for i, j in cross_seed_pairs])
    cs_v2m = (cos_mat[0, 1] + cos_mat[0, 2] + cos_mat[1, 2]) / 3.0
    cs_v4c = (cos_mat[10, 11] + cos_mat[10, 12] + cos_mat[11, 12]) / 3.0
    
    # Equal-seed-weighted average delta norm: average within each of the 4 seed groups first, then average the 4 seed groups!
    # Wait: if we average [v2_mined (0), v3_mined (8), v2_mined_s2 (2), v4c_8b_s3 (12)], how big is its norm relative to individual norms?
    w = np.zeros(K)
    for idx in range(K):
        s_group = [k for k in range(K) if seed_of[k] == seed_of[idx]]
        w[idx] = 1.0 / (4.0 * len(s_group))
    weighted_norm = np.sqrt(max(float(w @ gram @ w), 0.0))
    
    parts = name.split('.')
    cross_results.append({
        'name': name,
        'layer': int(parts[2]),
        'module': f"{parts[3]}.{parts[4]}",
        'mean_norm': norms_vec.mean(),
        'weighted_norm': weighted_norm,
        'cs_all': cs_all,
        'cs_v2m': cs_v2m,
        'cs_v4c': cs_v4c,
        'signal_norm': norms_vec.mean() * np.sqrt(max(cs_all, 0.0)), # estimated norm of the seed-invariant component!
        'v2m_signal_norm': norms_vec[[0,1,2]].mean() * np.sqrt(max(cs_v2m, 0.0)),
    })

df_cs = pd.DataFrame(cross_results)
print("Top 35 tensors by cross-seed cosine similarity (cs_all):")
print(df_cs.sort_values('cs_all', ascending=False)[['name', 'mean_norm', 'cs_all', 'cs_v2m', 'cs_v4c', 'v2m_signal_norm']].head(35).to_string(index=False))

print("\nTop 35 tensors by seed-invariant signal norm (v2m_signal_norm):")
print(df_cs.sort_values('v2m_signal_norm', ascending=False)[['name', 'mean_norm', 'cs_all', 'cs_v2m', 'cs_v4c', 'v2m_signal_norm']].head(35).to_string(index=False))
```