

Clear dose-response:
- **a=1.0** (≈0.89× fine-tune): paired **+1.17pp**, 6 wrong→right, **0 right→wrong**, no new invalid_json.
- **a=1.5** (≈1.33× fine-tune): paired **+0.20pp** (Δ/SE≈0.3, n.s.), 5 wrong→right, **4 right→wrong**, **invalid_json 5→12**, **cut 6→14**.

Overshooting the fine-tune's own change **destabilizes the output contract** (more broken JSON + cutoffs) with no net gain. So **a=1 is the sweet spot**. Let me revert to a=1 and confirm.

```python
# Revert to a=1 (from best_a1 backup) and verify it matches the original a=1
import os, shutil
from safetensors import safe_open
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
ed = edited()
bk = os.path.join(WORK, "best_a1")
# save each a=1 tensor back
for name in ed:
    p = os.path.join(bk, name + ".safetensors")
    with safe_open(p, framework="pt", device="cpu") as sf:
        t = sf.get_tensor(sf.keys()[0]).float()
    save_edit(name, t)
# verify now equals best_a1
ok = True
for name in ed:
    with safe_open(os.path.join(WORK,"edited",name+".safetensors"),framework="pt",device="cpu") as sf:
        cur=sf.get_tensor(sf.keys()[0]).float()
    with safe_open(os.path.join(bk,name+".safetensors"),framework="pt",device="cpu") as sf:
        ref=sf.get_tensor(sf.keys()[0]).float()
    o=load_original(name).float()
    rel=float((cur-o).norm()/o.norm())
    if float((cur-ref).abs().max())>1e-9: ok=False
    print("  a=1 restored", name, "relL2=%.5f"%rel)
print("reverted to a=1 exactly:", ok, "| edited n=", len(edited()))
```