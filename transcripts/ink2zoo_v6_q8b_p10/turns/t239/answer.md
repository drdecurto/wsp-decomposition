```python
# Free memory first, then compute rel rms with float32
import gc, torch
gc.collect()
for name in edited():
    o = load_original(name)
    d = (load(name) - o)
    print(name.split('model.layers.')[1], 'rel_rms=%.4f'%float(d.pow(2).mean().sqrt()/o.float().pow(2).mean().sqrt()))
    del o, d
    gc.collect()
```