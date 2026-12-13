

I have all 13 adapters. Now I'll compute the **robustness** of each candidate tensor's delta across all 13 adapters (element‑wise mean vs std → a t‑stat): a high value means the fine‑tunes *agree* on the change there (it carries the improvement), a low value means it's seed‑specific noise. This lets me pick the 8 tensors with the strongest shared signal and use their **mean delta** as a clean, robust direction.

```python
import os, json, numpy as np, torch
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
AD = list(globals()['ADAPTERS'])
top = json.load(open(WORK+"/top40_names.json"))
res=[]
for name in top:
    Ds=[]
    for a in AD:
        d = adapter_delta(a, name).float().numpy().astype(np.float32)
        Ds.append(d)
    D = np.stack(Ds,0)          # (13, rows, cols)
    mean = D.mean(0)            # consensus direction
    std  = D.std(0, ddof=1)
    t = np.abs(mean) / (std/np.sqrt(13) + 1e-9)   # per-element significance
    # robustness: mean t, and fraction of "significant" elements
    rob = t.mean(); sig = (t>1).mean()
    rel = np.linalg.norm(mean)/(np.linalg.norm(load_original(name).numpy())+1e-9)
    res.append((name, round(rob,3), round(float(sig),3), round(float(rel),5)))
res.sort(key=lambda x:-x[1])
print("tensor | meandt | fracSig | relL2(consensus)")
for r in res[:20]:
    print("  %-40s %7.3f %8.3f %10.5f"%(r[0],r[1],r[2],r[3]))
json.dump(res, open(WORK+"/robustness_top40.json","w"))
```