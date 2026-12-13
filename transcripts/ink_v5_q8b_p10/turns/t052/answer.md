```python
# Inspect hidden/activation patterns across layers quickly
import numpy as np, os
work = "$WSP_ROOT/wsp/runs/ink_v5_q8b_p10/work"
fwd = os.path.join(work, "fwd_6")
# Load hidden for layer 36 and 15, mean pool already applied? Return said pool mean, last=True -> per token? But saved as arrays.
# Let's just print shapes
for fname in sorted(os.listdir(fwd)):
    if fname.endswith(".npy"):
        arr = np.load(os.path.join(fwd, fname))
        print(fname, "shape:", arr.shape, "mean:", arr.mean(), "std:", arr.std())
```

