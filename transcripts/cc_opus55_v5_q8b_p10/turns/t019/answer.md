```python
# In decimal-mode rate cases, how much probability does the fraction-start (copy distance) token get at the answer start?
ti=np.load(F+'topk_ids.npy'); tl=np.load(F+'topk_logprobs.npy'); tlp=np.load(F+'token_logprobs.npy')
print(ti.shape, tl.shape, tlp.shape)
```