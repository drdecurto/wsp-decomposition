```python
import torch, numpy as np, json, pickle, os
work = "runs/ocqwen38max_zoo_q8b_p10/work"
factors = pickle.load(open(os.path.join(work,"consensus_factors.pkl"),"rb"))

# original norms for calibration
orig_norm = {}
for nm in factors:
    W = load_original(nm).float()
    orig_norm[nm] = float(W.norm())
    del W
for nm in sorted(orig_norm, key=lambda x:-orig_norm[x])[:8]:
    print(f"{nm:55s} orig_norm={orig_norm[nm]:9.1f} consensus_tot={sum(json.load(open(os.path.join(work,'consensus_svd_scalars.json')))[nm][:12]):.1f}")
```