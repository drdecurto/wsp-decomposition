```python
import sys, types
funcs = {}
for name, mod in sys.modules.items():
    if isinstance(mod, types.ModuleType):
        for attr in dir(mod):
            if attr in ("save_edit","drop_edit","load","load_original"):
                obj = getattr(mod, attr)
                if callable(obj):
                    funcs[attr] = obj
print("found functions:", list(funcs.keys()))
# Try using save_edit from found module
for k,v in funcs.items():
    if k == "save_edit":
        print("save_edit module", v.__module__)
        # test with original weight
        w0 = load_original("model.layers.30.mlp.gate_proj.weight")
        try:
            v("model.layers.30.mlp.gate_proj.weight", w0)
            print("save_edit succeeded")
        except Exception as e:
            print("save_edit error:", e)
```