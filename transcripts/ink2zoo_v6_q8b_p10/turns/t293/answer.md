```python
import os, json, torch
work = os.getcwd()
ed = os.path.join(work, "edited")
import safetensors.torch as st
tot = 0
for f in sorted(os.listdir(ed)):
    t = st.load_file(os.path.join(ed, f))[f[:-12]]
    orig = load_original(f[:-12])
    d = (t - orig)
    tot += d.norm().item()**2
    print(f[:-12], tuple(t.shape), "delta_norm=%.4f orig_norm=%.4f rel=%.4f" % (d.norm(), orig.norm(), d.norm()/orig.norm()))
print("total delta frobenius:", tot**0.5)
```