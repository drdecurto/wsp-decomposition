```python
# Check what the current edit equals, relative to original and zoo mean delta
import torch
for name in edited():
    orig = load_original(name)
    cur = load(name)
    d = cur - orig
    print(name, 'edit rms=%.3e'%float(d.pow(2).mean().sqrt()), 'rel=%.3e'%float(d.norm()/orig.norm()))
```