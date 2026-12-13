```python
# Hypothesis: after restart, load() may require a different name/path convention; inspect NAMES/CONFIG and test variants on one tensor.
print("type NAMES", type(NAMES), len(NAMES) if hasattr(NAMES,'__len__') else '')
print(NAMES[:5])
print("CONFIG keys", list(CONFIG.keys())[:20] if isinstance(CONFIG, dict) else CONFIG)

candidates = [
    "model.layers.22.mlp.gate_proj.weight",
    "model.layers.22.mlp.gate_proj.weight.safetensors",
    "$WSP_ROOT/models/Qwen3-8B/model.layers.22.mlp.gate_proj.weight",
]
for c in candidates:
    try:
        t = load(c)
        print("OK", c, t.shape, t.dtype)
        break
    except Exception as e:
        print("ERR", c, repr(e)[:150])
```