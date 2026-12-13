```python
# Hypothesis: Check the pairwise cosine of A across ALL 13 adapters in L0.q_proj so we know the exact LoRA initialization seed groups!
adapters = list(ADAPTERS)
A_mats = {}
for a in adapters:
    _, A, _ = adapter_factors(a, "model.layers.0.self_attn.q_proj.weight")
    A_mats[a] = A.numpy().flatten()
    A_mats[a] /= np.linalg.norm(A_mats[a])

sim_mat = pd.DataFrame(index=adapters, columns=adapters, dtype=float)
for a1 in adapters:
    for a2 in adapters:
        sim_mat.loc[a1, a2] = round(float(np.dot(A_mats[a1], A_mats[a2])), 3)
print(sim_mat.to_string())
```