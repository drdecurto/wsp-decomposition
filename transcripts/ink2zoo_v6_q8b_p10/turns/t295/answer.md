```python
import os, torch
import safetensors.torch as st
import numpy as np
work = os.getcwd()
ed = os.path.join(work, "edited")
tot2 = 0.0
for f in sorted(os.listdir(ed)):
    name = f[:-12]
    t = st.load_file(os.path.join(ed, f))["t"]
    orig = load_original(name)
    d = (t.float() - orig.float())
    tot2 += d.norm().item()**2
    print(name, tuple(t.shape), "delta=%.4f orig=%.4f rel=%.4f" % (d.norm(), orig.norm(), d.norm()/orig.norm()))
print("total delta frobenius:", tot2**0.5)
```