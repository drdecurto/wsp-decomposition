```python
# Hypothesis: load() may need full path or a special prefix; discover correct call convention without source.
import inspect, torch
print("load sig:", inspect.signature(load))
print("load_original sig:", inspect.signature(load_original))
print("save_edit sig:", inspect.signature(save_edit))
print("edited sig:", inspect.signature(edited))
print("adapter_tensors sig:", inspect.signature(adapter_tensors))
print("adapter_factors sig:", inspect.signature(adapter_factors))
print("adapter_delta sig:", inspect.signature(adapter_delta))

# Try a few calling conventions on a small tensor name (norm weights) quickly, catching errors.
test_names = [n for n in NAMES if "norm" in n][:3]
print("test_names:", test_names)
for tn in test_names[:1]:
    for arg in [tn, "model/" + tn, f"$WSP_ROOT/models/Qwen3-8B/{tn}"]:
        try:
            x = load(arg)
            print("OK load", repr(arg), x.shape)
            break
        except Exception as e:
            print("fail", repr(arg), type(e).__name__, str(e)[:120])
```