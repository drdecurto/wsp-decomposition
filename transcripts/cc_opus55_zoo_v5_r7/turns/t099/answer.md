```python
# Inspect fwd_10 meta for token ids / offsets to locate value-number-end positions
M=json.load(open('fwd_10/meta.json')); print({k:(str(v)[:150]) for k,v in M.items()})
A=np.load('fwd_10/mlp_act_L35.npy',mmap_mode='r'); print(A.shape)
```