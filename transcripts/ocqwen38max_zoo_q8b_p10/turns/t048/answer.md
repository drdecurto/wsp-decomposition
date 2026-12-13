```python
# Hypothesis: choose tensors by largest shared adapter change (norm across adapters), not the small consensus SVD edit.
import torch, json, math
from collections import defaultdict

# Use allowed tensors only
allowed_suffixes = ("q_proj.weight", "k_proj.weight", "v_proj.weight", "o_proj.weight",
                    "gate_proj.weight", "up_proj.weight", "down_proj.weight")
candidate_names = [n for n in NAMES if n.startswith("model.layers.") and n.endswith(allowed_suffixes)]
print("candidate tensors:", len(candidate_names))

# Compute mean squared delta norm across adapters efficiently from factors.
# change = scale * B @ A, Frobenius norm squared = scale^2 * trace(A @ B^T @ B @ A^T)
sumsq = defaultdict(float)
count = defaultdict(int)

# Use a subset of adapters first? use all 13 for robustness.
for a in ADAPTERS:
    for name in candidate_names:
        try:
            B, A, scale = adapter_factors(a, name)
        except Exception as e:
            continue
        # B: out x r, A: r x in
        # compute small r x r matrices
        BtB = B.T @ B
        AAt = A @ A.T
        # trace(B@A @ (B@A)^T) = trace(B A A^T B^T) = trace(A A^T B^T B)
        val = float(torch.sum(AAt * BtB))  # trace(AAt @ BtB) = elementwise sum if both symmetric? trace(XY)=sum_ij X_ij Y_ji; BtB symmetric, AAt symmetric => sum AAt*BtB
        norm2 = (float(scale)**2) * val
        sumsq[name] += norm2
        count[name] += 1
        del B, A, BtB, AAt

# average RMS norm
rows = []
for name in candidate_names:
    if count[name] > 0:
        mean_norm = math.sqrt(sumsq[name] / count[name])
        orig_norm = float(load_original(name).norm())
        rows.append((name, mean_norm, orig_norm, mean_norm / (orig_norm + 1e-12), count[name]))

rows.sort(key=lambda x: x[3], reverse=True)
print("\nTop 40 by mean adapter delta norm relative to original:")
for r in rows[:40]:
    print(f"{r[0]:60s} mean_delta_norm={r[1]:8.4f} orig_norm={r[2]:8.2f} rel={r[3]:.6f} n={r[4]}")

with open("runs/ocqwen38max_zoo_q8b_p10/work/top_adapter_tensor_norms.json", "w") as f:
    json.dump([{"name": r[0], "mean_delta_norm": r[1], "orig_norm": r[2], "rel": r[3], "count": r[4]} for r in rows], f)
```