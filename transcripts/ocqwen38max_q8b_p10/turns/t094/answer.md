```python
# Inspect saved arrays/labels to understand what fwd_4/fwd_5 measured and recover candidate features.
import os, json, pickle, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
for fn in ["tf4_labels.json","tf5_labels.json","tf5_decpos.pkl","A_dec.npy","A_bg.npy","v_null.npy","v_null_all.npy","v_null_s.npy","v_null_k100.npy","v_ans.npy"]:
    p=os.path.join(work,fn)
    if not os.path.exists(p): print(fn,"missing"); continue
    if fn.endswith(".json"):
        d=json.load(open(p)); print(fn, len(d)); print(d[:2])
    elif fn.endswith(".pkl"):
        d=pickle.load(open(p)); print(fn, type(d), len(d) if hasattr(d,'__len__') else ''); print(str(d)[:500])
    else:
        a=np.load(p); print(fn, a.shape, a.dtype)
print("\nfwd_4 meta:")
print(json.load(open(os.path.join(work,"fwd_4/meta.json"))))
print("\nfwd_5 meta:")
print(json.load(open(os.path.join(work,"fwd_5/meta.json"))))
```