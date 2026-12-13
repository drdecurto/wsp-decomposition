```python
# Hypothesis: Looking at the lowest cosine similarity (1 - cos_v3_v2) across all 252 tensors between v3_mined and v2_mined_s1 (which share the exact same LoRA seed 1!) will reveal where status-diverse training (needs_clarification, infeasible, unbounded) specifically redirected the weights, normalized by tensor scale!
print("Tensors with largest directional shift (lowest cos_v3_v2) between v3_mined and v2_mined_s1:")
print(df_diffs.sort_values('cos_v3_v2', ascending=True).head(25).to_string(index=False))

print("\nTensors with largest directional shift (lowest cos_views) between v2_random and v2_translated:")
print(df_diffs.sort_values('cos_views', ascending=True).head(25).to_string(index=False))
```