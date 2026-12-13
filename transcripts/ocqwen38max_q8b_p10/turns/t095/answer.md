```python
# Re-inspect pickle and arrays using binary mode.
import os, json, pickle, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
with open(os.path.join(work,"tf5_decpos.pkl"),"rb") as f:
    d=pickle.load(f)
print("tf5_decpos", type(d), len(d))
print(str(d)[:800])

for fn in ["A_dec.npy","A_bg.npy","v_null.npy","v_null_all.npy","v_null_s.npy","v_null_k100.npy","v_ans.npy"]:
    p=os.path.join(work,fn)
    if os.path.exists(p):
        a=np.load(p)
        print(fn, a.shape, a.dtype)
    else:
        print(fn, "missing")

print("\nfwd_4 meta:")
print(json.load(open(os.path.join(work,"fwd_4/meta.json"))))
print("\nfwd_5 meta:")
print(json.load(open(os.path.join(work,"fwd_5/meta.json"))))
```