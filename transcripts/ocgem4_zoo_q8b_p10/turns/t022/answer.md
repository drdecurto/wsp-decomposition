```python
# Hypothesis: Before running Pass 1, let's examine what the different adapter families (v2_mined, v3_mined, v4c) actually do to the vocabulary logits and MLP gates in layers 14-35, so we can construct a clean, principled initial 8-tensor edit for Pass 1.
# Let's check the logit projections of all down_proj and o_proj tensors that have high cross-seed cosine similarity (`cs_all > 0.20`).
top_writers = df_cs[df_cs['module'].isin(['mlp.down_proj', 'self_attn.o_proj'])].sort_values('cs_all', ascending=False).head(15)
print(top_writers[['name', 'mean_norm', 'cs_all', 'cs_v2m', 'cs_v4c', 'v2m_signal_norm']].to_string(index=False))

top_readers = df_cs[df_cs['module'].isin(['mlp.gate_proj', 'mlp.up_proj', 'self_attn.q_proj', 'self_attn.k_proj', 'self_attn.v_proj'])].sort_values('v2m_signal_norm', ascending=False).head(15)
print("\nTop reader/intermediate projections by v2m_signal_norm:")
print(top_readers[['name', 'mean_norm', 'cs_all', 'cs_v2m', 'cs_v4c', 'v2m_signal_norm']].to_string(index=False))
```