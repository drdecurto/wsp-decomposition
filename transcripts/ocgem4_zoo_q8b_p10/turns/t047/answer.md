```python
# Hypothesis: Understand why candidate_8 was chosen in runs 1-30! Let's check what L17 mlp.down_proj and the other tensors in candidate_8 do, and check all variables in globals() from runs 1-30.
for name in candidate_8:
    U, S, Vh = consensus_svd(name, ens_weights)
    print(f"{name:40s} S[:4]={S[:4].tolist()} frob={S.norm():.3f}")
```
