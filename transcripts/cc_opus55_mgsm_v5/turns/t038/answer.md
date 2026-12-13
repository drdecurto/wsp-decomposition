```python
# Hypothesis: specific late MLP neurons push "Ответ" over "Answer" at the final-line start in Russian. Compute per-neuron DLA on (Answer - Ответ) logit at dec positions.
print(tok.encode("Answer").ids, tok.encode("Ответ").ids, tok.encode("\n\nОтвет:").ids, tok.encode("\n\nAnswer:").ids)
a=np.load('fwd_3/mlp_act_L31.npy', mmap_mode='r'); print(a.shape, a.dtype)
print(np.load('fwd_3/hidden_L36.npy',mmap_mode='r').shape)
print(T[['lang','kind','last','pos']].head(3))
```