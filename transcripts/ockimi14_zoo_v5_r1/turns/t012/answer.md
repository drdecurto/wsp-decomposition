```python
# Release lingering allocations and inspect the virtual-memory limit causing mmap failures.
import resource, gc, os, glob
try:
    del factors, dd, stats
except Exception:
    pass
gc.collect()
print('rlimits', resource.getrlimit(resource.RLIMIT_AS), resource.getrlimit(resource.RLIMIT_DATA))
print('malloc arenas/maps', len(open('/proc/self/maps').readlines()))
print('smaps rollup', open('/proc/self/smaps_rollup').read()[:1200])
print('vars', [(k, str(type(v))) for k,v in list(globals().items()) if not k.startswith('_')][-30:])
# Empty PyTorch CPU cache if relevant and retry a small factor read.
B,A,s=adapter_factors('sft14b_mined','model.layers.0.self_attn.q_proj.weight')
print('factor retry', B.shape,A.shape,s)
```