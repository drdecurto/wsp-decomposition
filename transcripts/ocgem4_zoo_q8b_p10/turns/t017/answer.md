```python
# Hypothesis: Look at the singular value spectrum of the consensus deltas in Python run 16:
# For `model.layers.35.mlp.down_proj.weight`, S = [0.443, 0.217, 0.076, ...]! Over 98.5% of the Frobenius norm of the consensus delta is concentrated in the top 8 singular values (and 95% in just the top 2 singular values)!
# Let's check the singular value spectra of the consensus deltas across ALL top tensors (gate_proj, up_proj, down_proj, o_proj)!
for tname in [
    "model.layers.35.mlp.gate_proj.weight",
    "model.layers.30.mlp.gate_proj.weight",
    "model.layers.29.mlp.gate_proj.weight",
    "model.layers.34.mlp.gate_proj.weight",
    "model.layers.22.mlp.gate_proj.weight",
    "model.layers.25.mlp.gate_proj.weight",
    "model.layers.35.mlp.up_proj.weight",
    "model.layers.34.mlp.up_proj.weight",
    "model.layers.30.mlp.up_proj.weight",
    "model.layers.29.mlp.up_proj.weight",
    "model.layers.17.mlp.down_proj.weight",
    "model.layers.14.mlp.down_proj.weight",
]:
    U, S, Vh = consensus_svd(tname, ens_weights)
    tot = float(torch.norm(S))
    r1 = float(S[0] / tot)
    r4 = float(torch.norm(S[:4]) / tot)
    r8 = float(torch.norm(S[:8]) / tot)
    r16 = float(torch.norm(S[:16]) / tot)
    print(f"{tname:40s} | tot={tot:.4f} | r1={r1:.3f} | r4={r4:.3f} | r8={r8:.3f} | r16={r16:.3f} | S[:5]={S[:5].numpy().round(3)}")
```