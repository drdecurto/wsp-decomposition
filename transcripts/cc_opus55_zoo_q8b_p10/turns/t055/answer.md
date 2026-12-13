```python
# Hypothesis: locate the first-key slot (token ' "' after '{\n',' ' at response start) in each text; find units active there but silent at all other positions (incl. later key slots)
D6='fwd_6/'; m6=json.load(open(D6+'meta.json')); print({k:str(v)[:120] for k,v in m6.items()})
A6={l:np.load(D6+f'mlp_act_L{l}.npy',mmap_mode='r') for l in [30,32,33,34,35]}; print(A6[35].shape)
tk6=np.load(D6+'topk_ids.npy'); print(tk6.shape)
```