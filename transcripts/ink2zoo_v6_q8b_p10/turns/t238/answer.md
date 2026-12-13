```python
# Check how the saved edit was constructed (ratio 4.39e-03 etc). Print relative rms per tensor and what 4.4% corresponds to
for name in edited():
    o = load_original(name)
    d = load(name) - o
    print(name.split('model.layers.')[1], 'rel_rms=%.4f'%float(d.pow(2).mean().sqrt()/o.pow(2).mean().sqrt()), 'delta_norm/o_norm=%.5f'%float(d.norm()/o.norm()))
```