```python
import os, torch
import safetensors.torch as st
work = os.getcwd()
ed = os.path.join(work, "edited")
for f in sorted(os.listdir(ed)):
    name = f[:-12]
    t = st.load_file(os.path.join(ed, f))
    print(f, list(t.keys()))
    break
```