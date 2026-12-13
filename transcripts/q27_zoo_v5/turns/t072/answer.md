

The edits live in `WORK/edited/<name>.safetensors`. My `load(name)` call hit the wrong path. Let me understand the exact `load`/`save_edit`/`edited` semantics so I can reliably compute deltas.

```python
# Understand load/save_edit/edited semantics by testing on edited vs non-edited tensors
import os, torch, safetensors.torch as st
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
ed = edited()
print("edited():", ed)

# Test load() on an EDITED tensor and a NON-edited tensor, with error capture
for name in [ed[0], "model.layers.0.mlp.gate_proj.weight"]:
    try:
        t = load(name)
        print("load OK  ", name, tuple(t.shape), t.dtype)
    except Exception as e:
        print("load FAIL", name, repr(e)[:120])

# load_original on edited tensor
name=ed[0]
try:
    o=load_original(name); print("load_original OK", name, tuple(o.shape))
except Exception as e:
    print("load_original FAIL", repr(e)[:120])

# read the saved edited tensor directly
p=os.path.join(WORK,"edited",name+".safetensors")
d=st.load_file(p)
print("direct read edited:", list(d.keys()), tuple(d[list(d.keys())[0]].shape))
```