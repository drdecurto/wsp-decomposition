```python
# Reconstruct state: check NAMES format, current edit folder, and original weight norms vs delta norms
import json, os, torch
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
print("edited dir:", os.listdir(work+"/edited") if os.path.isdir(work+"/edited") else "missing")
print(NAMES[:5], "...", len(NAMES))
short = [n for n in NAMES if "model.layers.35.mlp.gate_proj" in n]
print(short)
```