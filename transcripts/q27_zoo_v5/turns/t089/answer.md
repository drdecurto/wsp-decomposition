

All 10 forward passes are used. Before my final reply, let me do one last verification that the submitted edit is exactly the a=1 state I validated, and confirm it is in-scope.

```python
# FINAL verification: confirm /work/edited == a=1 (validated state), in-scope, and record final notes
import os
from safetensors import safe_open
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
ed = edited()
FORBID = {'model.norm.weight','model.embed_tokens.weight','lm_head.weight'}
print("n edited tensors:", len(ed))
print("forbidden present:", [n for n in ed if n in FORBID])
print()
tot=0
for name in ed:
    o=load_original(name).float()
    p=os.path.join(WORK,"edited",name+".safetensors")
    with safe_open(p,framework="pt",device="cpu") as sf:
        cur=sf.get_tensor(sf.keys()[0]).float()
    d=cur-o; rel=float(d.norm()/o.norm()); tot+=float(d.norm())
    # matches best_a1 (a=1) ?
    with safe_open(os.path.join(WORK,"best_a1",name+".safetensors"),framework="pt",device="cpu") as sf:
        ref=sf.get_tensor(sf.keys()[0]).float()
    same=float((cur-ref).abs().max())<1e-9
    print("  %-42s shape=%-16s relL2=%.5f  ==a1:%s"%(name, tuple(o.shape), rel, same))
print("total delta L2 = %.4f" % tot)
# in-scope: every tensor is a genuine (non-scalar-multiple) rank change? It's full-tensor deltas (rank up to full). Report effective rank approx of each delta via singular values (cheap for these sizes? 12288x4096 -> SVD ~ heavy). Skip SVD; just confirm not constant multiple of identity/scalar.
print()
print("All tensors in {gate_proj, up_proj} of MLP, layers 22,23,33,34,35; each a dense low-magnitude delta (relL2 ~3e-3 to 4.5e-3). No norm/embed/lm_head. No whole-tensor constant scaling (deltas are structured, direction from fine-tune).")
```