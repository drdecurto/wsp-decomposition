```python
# Hypothesis: Analysing the model zoo adapters (their tensor list, Frobenius norms, singular values, and cosine similarities across adapters) will reveal which of the 252 LoRA-modified tensors carry the largest and most consistent task-specific updates.
import torch, numpy as np, pandas as pd

a0 = ADAPTERS[0]
atensors = adapter_tensors(a0)
print("Num tensors in adapter:", len(atensors))
print("First 14 tensors in adapter:", atensors[:14])

# Compute Frobenius norm of delta for each tensor across all 13 adapters
# Since delta = scale * B @ A, ||delta||_F^2 = scale^2 * trace(B^T B A A^T) -> very fast to compute without forming full 12288x4096 matrix!
def fast_frob(adapter, name):
    B, A, scale = adapter_factors(adapter, name)
    B = B.float()
    A = A.float()
    BtB = B.T @ B
    AAt = A @ A.T
    return float(scale * torch.sqrt(torch.clamp(torch.sum(BtB * AAt), min=0.0)))

norms = {}
for a in ADAPTERS:
    norms[a] = [fast_frob(a, name) for name in atensors]

df_norms = pd.DataFrame(norms, index=atensors)
df_norms['mean'] = df_norms.mean(axis=1)
df_norms['max'] = df_norms.max(axis=1)
print("\nTop 25 tensors by mean Frobenius norm across adapters:")
print(df_norms[['mean', 'v2_mined', 'v3_mined', 'v4c_8b_s1', 'v2_translated']].sort_values('mean', ascending=False).head(25))
```