```python
# Inspect adapter file layout directly, avoiding repeated model mmaps, and check that weight access now works.
print('zoo files',glob.glob(zoo+'/*')[:30])
for a in ADAPTERS[:1]:
    print(a,glob.glob(zoo+'/'+a+'/*'))
print('model small tensor',load_original('model.layers.0.input_layernorm.weight').shape)
print('load globals',load_original.__globals__.keys())
print('status',[x for x in open('/proc/self/status').read().splitlines() if x.startswith(('VmSize','VmRSS','VmData'))])
```