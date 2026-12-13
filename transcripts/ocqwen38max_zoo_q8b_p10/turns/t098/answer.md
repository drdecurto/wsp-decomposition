```python
# Hypothesis: after restart, some prelude variables (MODEL/_IDX) are wrong; inspect and possibly repair them so load/save work.
import os, json
print("env WSP_MODEL", os.environ.get("WSP_MODEL"))
print("env WSP_PRACTICE", os.environ.get("WSP_PRACTICE"))
print("env WSP_WORK", os.environ.get("WSP_WORK"))
print("env WSP_ZOO", os.environ.get("WSP_ZOO"))
print("global MODEL", globals().get("MODEL"))
print("global PRACTICE", globals().get("PRACTICE"))
print("global WORK", globals().get("WORK"))
print("_ED", globals().get("_ED"))
try:
    print("_IDX sample", {k:_IDX[k] for k in list(_IDX)[:3]})
    print("idx for target", _IDX.get("model.layers.22.mlp.gate_proj.weight"))
except Exception as e:
    print("idx err", e)
print("edited files", sorted(os.listdir(globals().get('_ED', WORK + '/edited')))[:20])
```