```python
# Inspect the candidate serialization (it stores factors/metadata rather than full tensors).
for n in targets[:2]:
    x=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
    print(n,type(x),list(x.keys()) if isinstance(x,dict) else '')
    if isinstance(x,dict):
        for k,v in x.items(): print(' ',k, type(v).__name__, tuple(v.shape) if torch.is_tensor(v) else str(v)[:1000])
print('torch default dtype',torch.get_default_dtype(),'threads',torch.get_num_threads())
```