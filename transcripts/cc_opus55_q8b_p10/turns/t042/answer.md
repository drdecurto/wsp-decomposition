```python
# Recover E1 structure and the fwd_2 data (hint direction per layer)
E=load('model.layers.16.mlp.down_proj.weight')-load_original('model.layers.16.mlp.down_proj.weight')
U,S,V=torch.linalg.svd(E,full_matrices=False); print('sv',S[:3])
print(os.listdir(f'{W}/fwd_2')); m2=json.load(open(f'{W}/fwd_2/meta.json')); print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in m2.items()})
tr=json.load(open(f'{W}/tf2_recs.json')); print(type(tr),len(tr), (tr[0] if isinstance(tr,list) else list(tr)[:5]))
```