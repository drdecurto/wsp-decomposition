```python
# Avoid overwritten notebook helpers: inspect their signatures and compare saved tensors via safetensors directly.
import inspect
print('load_original',inspect.signature(load_original),str(load_original)[:300])
print('load',inspect.signature(load),str(load)[:300])
print('save_edit',inspect.signature(save_edit))
print('NAMES sample',NAMES[:5], 'D32',type(D32),getattr(D32,'shape',None))
for d in ['candidate_exp1','candidate_exp8','candidate_null32','edited']:
    print('\n',d)
    for p in glob.glob(work+'/'+d+'/*'):
        print(os.path.basename(p),os.path.getsize(p))
        if p.endswith('.safetensors'):
            from safetensors import safe_open
            with safe_open(p,framework='pt') as f:
                print(' keys',list(f.keys()))
                for name in f.keys():
                    t=f.get_tensor(name)
                    print(name,tuple(t.shape),'nonzero vs zero',torch.count_nonzero(t).item(),'norm',t.norm().item())
```