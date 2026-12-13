```python
# Hypothesis: edit A was too weak because final-RMSNorm scaling / detector magnitude was mis-estimated. Recompute actual predicted logit push.
import numpy as np
print(open('tf5_meta.json').read()[:600])
print(os.listdir('fwd_5'))
det=np.load('det_w_L31_33.npy',allow_pickle=True); print(type(det), getattr(det,'shape',None), det.dtype)
```