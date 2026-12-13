```python
# Hypothesis: Look at Python run 17: EVERY SINGLE ONE of these consensus deltas is dominated by a Rank-1 to Rank-4 structure (r1 is 80%-92% of the entire Frobenius norm, and r4 is 90%-96%!).
# Let's check why: in a single LoRA adapter, is the delta also rank-1 dominated, or does averaging across seeds cancel out the rank-15 random noise and leave a ultra-low-rank (rank 1-4) causal signal?
for tname in ["model.layers.35.mlp.down_proj.weight", "model.layers.35.mlp.gate_proj.weight", "model.layers.30.mlp.gate_proj.weight", "model.layers.17.mlp.down_proj.weight"]:
    U1, S1, _ = consensus_svd(tname, {'v3_mined': 1.0})
    tot1 = float(torch.norm(S1))
    print(f"Single adapter (v3_mined) {tname:38s} | tot={tot1:.4f} | r1={S1[0]/tot1:.3f} | r4={torch.norm(S1[:4])/tot1:.3f} | S[:6]={S1[:6].numpy().round(3)}")
```