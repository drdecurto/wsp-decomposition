```python
# Release the remaining large recipe-stat dictionaries and inspect whether mmap failures are from VM accounting rather than resident memory.
for nm in ['zoo_svd','norms','ats']:
    if nm in globals(): del globals()[nm]
gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
print('maps count',len(open('/proc/self/maps').readlines()))
print('vm data GB',[(x) for x in open('/proc/self/status').read().splitlines() if x.startswith(('VmSize','VmData','VmRSS'))])
# Try a model tensor in a different file; full load is required by save_edit anyway.
try:
    n='model.layers.39.mlp.up_proj.weight'; x=load_original(n)
    print('up39 OK',x.shape,float(x.norm()))
    del x
except Exception as e: print(type(e).__name__,e)
print('baseline ids files',glob.glob(work+'/*ids.json'))
```