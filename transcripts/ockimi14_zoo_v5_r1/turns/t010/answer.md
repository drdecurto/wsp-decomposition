```python
# Check resource limits and free memory after adapter mmap failure.
print(open('/proc/meminfo').read()[:800])
print('cgroup',glob.glob('/sys/fs/cgroup/*'))
for p in ['/sys/fs/cgroup/memory.max','/sys/fs/cgroup/memory.current','/sys/fs/cgroup/memory/memory.limit_in_bytes']:
 if os.path.exists(p): print(p,open(p).read())
print('process',open('/proc/self/status').read()[:1500])
print('adapter files',glob.glob('$WSP_ROOT/wsp/zoo14b/*')[:20])
print('torch threads',torch.get_num_threads())
print('try small original',load_original('model.layers.39.mlp.down_proj.weight').shape)
```