```python
# Good to know: calling adapter_factors across 252 * 10 adapters in one loop without garbage collection or caching can hit memory limit if safetensors handles accumulate!
# Let's check memory usage and compute inner products directly from (B, A) factors without QR/SVD on 252*3 matrices at once, and save the summary table to disk (`df_comp.csv`).
import gc, json, os, math
import numpy as np
import pandas as pd
import torch

def get_ba(a_name, tname):
    B, A, scale = adapter_factors(a_name, tname)
    s = math.sqrt(abs(scale))
    return (B.float() * s), (A.float() * s * (1.0 if scale >= 0 else -1.0))

def trace_inner(B1, A1, B2, A2):
    # Tr((B1 A1)^T (B2 A2)) = Tr((B1^T B2) (A2 A1^T))
    return torch.sum((B1.T @ B2) * (A1 @ A2.T)).item()

# Let's compute for each of the 252 tensors the Frobenius norms and cosine similarities between key adapters: v2_mined, v3_mined, v4c_8b_s3, v2_translated
t_names = adapter_tensors(ADAPTERS[0])
rows_comp = []
for name in t_names:
    parts = name.split('.')
    L = int(parts[2])
    mod = '.'.join(parts[3:5])
    B2, A2 = get_ba('v2_mined', name)
    B3, A3 = get_ba('v3_mined', name)
    B4, A4 = get_ba('v4c_8b_s3', name)
    Bt, At = get_ba('v2_translated', name)
    n2 = math.sqrt(max(0.0, trace_inner(B2, A2, B2, A2)))
    n3 = math.sqrt(max(0.0, trace_inner(B3, A3, B3, A3)))
    n4 = math.sqrt(max(0.0, trace_inner(B4, A4, B4, A4)))
    nt = math.sqrt(max(0.0, trace_inner(Bt, At, Bt, At)))
    c23 = trace_inner(B2, A2, B3, A3) / (n2 * n3 + 1e-12)
    c34 = trace_inner(B3, A3, B4, A4) / (n3 * n4 + 1e-12)
    c3t = trace_inner(B3, A3, Bt, At) / (n3 * nt + 1e-12)
    rows_comp.append({
        'name': name, 'L': L, 'mod': mod,
        'n_v2m': round(n2, 4), 'n_v3m': round(n3, 4), 'n_v4c': round(n4, 4), 'n_tr': round(nt, 4),
        'cos_23': round(c23, 4), 'cos_34': round(c34, 4), 'cos_3t': round(c3t, 4),
        'shared_34': round(math.sqrt(max(0.0, trace_inner(B3, A3, B4, A4))), 4)
    })
gc.collect()
df_comp = pd.DataFrame(rows_comp)
df_comp.to_csv(os.path.join(WORK, "df_comp.csv"), index=False)
print("Saved df_comp.csv! Top 25 by shared_34 (sqrt of inner product between v3_mined and v4c_8b_s3):")
print(df_comp.sort_values('shared_34', ascending=False).head(25).to_string(index=False))
```