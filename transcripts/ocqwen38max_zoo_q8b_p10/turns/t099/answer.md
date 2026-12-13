```python
# Hypothesis: notes.md or backup metadata contains the analysis that led to current 8-tensor edit; read them.
import os, json
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
for f in ["notes.md", "NOTES.md"]:
    p=os.path.join(work,f)
    if os.path.exists(p):
        print("==", f)
        print(open(p).read()[:8000])

# inspect backup dir: maybe it has tensors for the previous best edit
b=os.path.join(work,"backup_fullview_avg_s1")
print("\nbackup files", os.listdir(b))
from safetensors.torch import load_file as _lf
# load one to see shape/norm
t=_lf(os.path.join(b,"model.layers.22.mlp.gate_proj.weight.safetensors"))
print(t.keys())
tt=list(t.values())[0]
print("shape", tt.shape, "dtype", tt.dtype)
```