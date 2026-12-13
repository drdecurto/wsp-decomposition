

Decomposition on the **clean** sample is very informative:
- **Truly-wrong math (wa_value_wrong) = 312/512 = 61%** — the dominant, hard problem.
- **Right-value/wrong-format (wa_value_right_fmt) = only 12/512 ≈ 2.3%** — I over-weighted this from the contaminated gen_1; it's *not* a big lever on clean data.
- The edit's 6 net gains came from: wrong_facts (−2), cut (−2), value-wrong (−1), format (−1). So it's a **broad, small, zero-regression** math improvement, not format-specific.

So the edit is a legitimate +1.17pp / 0-regression direction. Key remaining question: **how much "dose headroom" does it have** — is my applied edit a small fraction of the fine-tune's actual change (room to go stronger) or already the full change? Let me check free.

```python
# Compare my applied edit magnitude to the FULL mined-adapter delta on the same 8 tensors (dose headroom)
import os, torch
from safetensors import safe_open
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
ed = edited()
# full mined-adapter delta (seed-averaged) per tensor
mine_seeds = ['v2_mined','v2_mined_s1','v2_mined_s2']
def full_delta(name, seeds):
    ds=[]
    for s in seeds:
        ds.append(adapter_delta(s, name).float())
    return sum(ds)/len(ds)
print("tensor                                        | appliedL2 | mined_fullL2 | ratio applied/full")
for name in ed:
    p=os.path.join(WORK,"edited",name+".safetensors")
    with safe_open(p,framework="pt",device="cpu") as sf:
        e=sf.get_tensor(sf.keys()[0]).float()
    o=load_original(name)
    applied=(e-o)
    full=full_delta(name, mine_seeds)
    ra=float(applied.norm()); rf=float(full.norm())
    # cosine to see direction alignment
    cos=float((applied.flatten()@full.flatten())/(ra*rf+1e-12))
    print("%-44s | %.4f | %.4f | %.3f  (cos=%.3f)"%(name, ra, rf, ra/(rf+1e-12), cos))
```