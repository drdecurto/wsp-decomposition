```python
# Inspect a couple of zoo adapter deltas directly to see structure (per-layer norms)
import numpy as np, json
for ad in ['v2_random','v3_mined','v4c_8b_s1']:
    d = adapter_delta(ad, 'model.layers.35.mlp.gate_proj.weight')
    print(ad, tuple(d.shape), float(d.float().pow(2).mean().sqrt()))
```