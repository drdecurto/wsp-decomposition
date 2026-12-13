

Now I understand the API. Key finding from the crashed cell: the mined 8‑tensor edit raises the **gold answer‑segment logprob by +0.60 nats on 98% of 1024 teacher‑forced texts** (fwd_3=orig, fwd_4=edited), yet greedy generation acc is flat (Δ +0.002). So the edit makes the gold answer *more likely* but the bottleneck is elsewhere (facts/status/format) or the nudge is too weak to flip greedy picks. A strength sweep is the decisive next test. First, cheap prep: edit magnitude, fwd text mapping, and a look at the concrete failure types.

```python
import os, json, numpy as np, torch
from safetensors import safe_open
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
def jload(n): return json.load(open(os.path.join(WORK,n)))
# 1) current edit relative L2 per tensor
print("=== CURRENT EDIT relL2 (edited - original) ===")
for name in edited():
    o = load_original(name).numpy()
    with safe_open(os.path.join(WORK,"edited",name+".safetensors"), framework="pt") as f:
        e = f.get_tensor("t").numpy()
    d = e-o
    print("  %-40s relL2=%.5f  maxabs=%.4g  fro=%.3g" % (name, np.linalg.norm(d)/(np.linalg.norm(o)+1e-10), np.abs(d).max(), np.linalg.norm(d)))
# 2) tf_items structure
for n in ["tf_items.json","tf_items2.json"]:
    d=jload(n); print("\n== %s =="%n, type(d).__name__, len(d) if hasattr(d,'__len__') else '')
    print(str(d)[:250])
# 3) fwd_3 vs fwd_4 per-text mean, and confirm which is which via meta if 'model' present
for d in ["fwd_3","fwd_4"]:
    m=jload(d+"/meta.json")
    keys=[k for k in m if k!="n_tokens"]
    print("\n", d, "meta keys", keys, {k:m[k] for k in keys if k!='n_texts'})
```