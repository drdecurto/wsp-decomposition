

The current 8-tensor mined edit is essentially a no‑op on the paired 440 problems (Δ +0.002, SE 0.004, net +1). I need to understand why and redesign. Let me dump the decisive state: zoo adapter descriptions, the actual magnitude of my current edit, and what fwd_3/fwd_4 (teacher‑forced gold log‑probs) show.

```python
import os, json, numpy as np, torch
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
def jload(n): return json.load(open(os.path.join(WORK,n)))
# 1) adapter descriptions
print("=== ZOO ADAPTERS ===")
import importlib
try:
    import ADAPTERS, ZOO_INFO
    for a in ADAPTERS:
        desc = ZOO_INFO.get(a,{}).get("description","?")
        print(a, "::", desc[:160])
except Exception as e:
    print("zoo access err", e)
# 2) current edit relative magnitude
print("\n=== CURRENT EDIT (load - load_original) ===")
for name in edited():
    o = load_original(name).numpy(); e = load(name).numpy()
    d = e-o
    print("%-40s relL2=%.5f maxabs=%.5f" % (name, np.linalg.norm(d)/(np.linalg.norm(o)+1e-9), np.abs(d).max()))
# 3) fwd_3 vs fwd_4
a3 = np.load(WORK+"/fwd_3/token_logprobs.npy")
a4 = np.load(WORK+"/fwd_4/token_logprobs.npy")
print("\n=== fwd_3 vs fwd_4 shapes ===", a3.shape, a4.shape)
def maskmean(A):
    m = ~np.isnan(A); return m, A[m]
m3,a3v=maskmean(a3); m4,a4v=maskmean(a4)
print("fwd3 mean toklogprob %.4f  fwd4 %.4f  (diff fwd4-fwd3 %.4f)"%(a3v.mean(), a4v.mean(), a4v.mean()-a3v.mean()))
# per-text mean (row-wise, ignoring NaN)
def rowmean(A):
    with np.errstate(invalid='ignore'):
        r = np.nanmean(A, axis=1)
    return r
r3=rowmean(a3); r4=rowmean(a4)
print("per-text mean: fwd3 %.4f fwd4 %.4f; frac fwd4>fwd3 = %.4f"%(r3.mean(),r4.mean(), (r4>r3).mean()))
```