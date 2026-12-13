```python
# Look at `cos_23` and `cos_34` when we sort by `cos_23` or `cos_34`!
# Wait: why is `cos_23` ~0.18-0.32 for `gate_proj`? What is `cos_23` and `cos_34` for `down_proj`, `o_proj`, `v_proj`, `q_proj`, `k_proj`?!
print("Top 25 tensors by cos_23 (cosine similarity between v2_mined and v3_mined):")
print(df_comp.sort_values('cos_23', ascending=False).head(25).to_string(index=False))

print("\nTop 25 tensors by cos_34 (cosine similarity between v3_mined and v4c_8b_s3):")
print(df_comp.sort_values('cos_34', ascending=False).head(25).to_string(index=False))
```