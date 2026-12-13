We need continue with targeted, measurable experiment, not commit unsupported edits.```python
# Hypothesis: shared late-layer adapter changes may isolate the small set of useful tensors for a causal test.
print("state", [k for k in globals() if k in ("NAMES", "CONFIG", "ZOO_INFO", "load", "adapter_tensors", "adapter_delta", "save_edit", "drop_edit", "edited")])
print("adapters", list(ZOO_INFO) if "ZOO_INFO" in globals() else "unavailable")
print("work", __import__("os").listdir("$WSP_ROOT/wsp/runs/ocgpt6luna_zoo_q8b_p10/work") if __import__("os").path.isdir("$WSP_ROOT/wsp/runs/ocgpt6luna_zoo_q8b_p10/work") else "check path")
```