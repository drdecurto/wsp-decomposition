```python
# Hypothesis: Absolute Frobenius norm depends on matrix size (gate/up are 12288x4096 while k/v are 1024x4096). Measuring inter-adapter cosine similarity (consensus across different seeds/curricula) and norm of the mean delta divided by average individual norm will reveal where the adapters agree on specific functional directions.
import torch, numpy as np, pandas as pd

def fast_inner(B1, A1, s1, B2, A2, s2):
    # trace(s1 * s2 * A1^T B1^T B2 A2) = s1 * s2 * sum((B1^T B2) * (A1 A2^T))
    return float(s1 * s2 * torch.sum((B1.T @ B2) * (A1 @ A2.T)))

# Compute consensus score for each tensor across all 13 adapters:
# Let D_bar = (1/K) sum_k D_k. Then ||D_bar||_F^2 = (1/K^2) sum_{j,k} <D_j, D_k>.
# Consensus ratio = ||D_bar||_F / mean_k ||D_k||_F (ranges from 1/sqrt(K) for orthogonal noise to 1.0 for identical deltas).
results = []
for name in atensors:
    factors = [adapter_factors(a, name) for a in ADAPTERS]
    factors = [(B.float(), A.float(), float(s)) for B, A, s in factors]
    K = len(factors)
    gram = np.zeros((K, K))
    for i in range(K):
        for j in range(i, K):
            val = fast_inner(*factors[i], *factors[j])
            gram[i, j] = val
            gram[j, i] = val
    indiv_norms = np.sqrt(np.maximum(np.diag(gram), 1e-12))
    mean_delta_norm = np.sqrt(max(gram.mean(), 0.0))
    consensus = mean_delta_norm / indiv_norms.mean()
    
    # Also compute cosine between different families of adapters: e.g., v2_mined vs v3_mined vs v4c_8b_s1
    # Indices: v2_mined=0, v2_random=4, v3_mined=8, v3_random=9, v4c_8b_s1=10
    cos_mat = gram / np.outer(indiv_norms, indiv_norms)
    off_diag_cos = (cos_mat.sum() - K) / (K * (K - 1))
    
    parts = name.split('.')
    layer = int(parts[2])
    module = f"{parts[3]}.{parts[4]}"
    results.append({
        'name': name,
        'layer': layer,
        'module': module,
        'mean_norm': indiv_norms.mean(),
        'mean_delta_norm': mean_delta_norm,
        'consensus': consensus,
        'off_diag_cos': off_diag_cos,
        'cos_v2m_v3m': cos_mat[0, 8],
        'cos_v3m_v4c': cos_mat[8, 10],
        'cos_v2r_v2t': cos_mat[4, 7], # random vs translated (base-only)
    })

df_cons = pd.DataFrame(results)
print("Top 30 tensors by mean_delta_norm (norm of the consensus delta across 13 adapters):")
print(df_cons.sort_values('mean_delta_norm', ascending=False)[['name', 'mean_norm', 'mean_delta_norm', 'off_diag_cos', 'cos_v3m_v4c']].head(30).to_string(index=False))

print("\nTop 30 tensors by off_diag_cos (strongest directional agreement across all 13 adapters):")
print(df_cons.sort_values('off_diag_cos', ascending=False)[['name', 'mean_norm', 'mean_delta_norm', 'off_diag_cos', 'cos_v3m_v4c']].head(30).to_string(index=False))
```