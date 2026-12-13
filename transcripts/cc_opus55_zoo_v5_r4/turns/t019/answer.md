All 13 adapters match their metadata on structure: rank 16 and scale 2.0 (α32 / r16) on all 252 tensors, full effective rank, and the same 7 projection types across 36 layers. So the only metadata problem found is the v3 seed label. That run took 254 s, so I'll avoid full SVD sweeps from now on.

Before spending any forward passes I need the format of a `forward` block, which I don't know. This cell looks for usage documentation among the kernel's private globals and docstrings:

```python
import inspect
G = globals()
for k in sorted(G):
    if k.startswith('_') and not k.startswith('__builtins'):
        v = G[k]; s = repr(v)
        print(f"{k}: {type(v).__name__} = {s[:300]}")
for fn in ('edited', 'drop_edit', 'delete_entries', 'save_edit', 'load'):
    print(f"--- {fn}\n{inspect.getdoc(G[fn])}")
with open('notes.md', 'a') as fh:
    fh.write("- run 16: all 13 adapters r16/scale2 on 252 tensors (7 proj x 36 layers), full rank -> structure metadata OK; only v3 seed label wrong. (full SVD sweep costs ~250s; avoid)\n")
```