```python
# hypothesis: measure edit sizes without loading everything at once; use memmap-like safetensors reads one at a time
import os, torch
import safetensors.torch as st
work = os.getcwd()
ed = os.path.join(work, "edited")
import gc
tot2 = 0.0
for f in sorted(os.listdir(ed)):
    name = f[:-12]
    t = st.load_file(os.path.join(ed, f))["t"].float()
    orig = load_original(name).float()
    d = t - orig
    tot2 += d.norm().item()**2
    del t, orig, d
    gc.collect()
    print(name, "done")
print("total delta frobenius:", tot2**0.5)
```