```python
# Inspect the shard index: select candidates whose full original tensors reside in mappable shards, avoiding the unavailable late-layer shard.
for layer in [39,38,35,32]:
    for p in ['gate_proj','up_proj','down_proj']:
        n=f'model.layers.{layer}.mlp.{p}.weight'
        print(n,_IDX[n])
print('limit',resource.getrlimit(resource.RLIMIT_AS))
print('status',[x for x in open('/proc/self/status').read().splitlines() if x.startswith(('VmSize','VmRSS','VmData'))])
# Check which model shard files are already mappable with a tiny tensor from each.
for shard in sorted(set(_IDX.values())):
    ns=[n for n,s in _IDX.items() if s==shard and 'layernorm' in n]
    if ns:
        try: print(shard,'OK',load_original(ns[0]).shape)
        except Exception as e: print(shard,'FAIL',str(e)[:100])
```