```python
# Resolve the harness output path and compare consensus rankings across final layers and projection types.
import glob
print('gen paths',glob.glob('$WSP_ROOT/**/gen_7_original.jsonl',recursive=True)[:10])
print('cwd',os.getcwd())
zs['fullname']='model.layers.'+zs.layer.astype(str)+'.'+(zs.proj.str.contains('proj').map({True:'',False:''})) # placeholder
# Explicit candidate ranking.
for metric in ['rel','mined_cos','mined_snr','random_cos','random_snr','v4c_cos','v4c_snr']:
    q=zs.sort_values(metric,ascending=False).head(16)
    print('\nTOP',metric)
    print(q[['layer','proj',metric]].to_string(index=False))
print('\nLATE LAYERS')
print(zs[zs.layer>=34].to_string(index=False))
```