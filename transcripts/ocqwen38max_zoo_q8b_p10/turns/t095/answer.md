```python
# Hypothesis: helper load() path handling changed or needs inspection; read kernel_server.py and locate allowed model files so we can proceed safely.
import inspect, os, json, sys
try:
    print(inspect.getsource(load))
except Exception as e:
    print("load source err", e)
try:
    print(inspect.getsource(load_original))
except Exception as e:
    print("load_original source err", e)
try:
    print(inspect.getsource(save_edit))
except Exception as e:
    print("save_edit source err", e)

# try listing model dir with absolute path?
model_dir="$WSP_ROOT/models/Qwen3-8B"
try:
    print(os.listdir(model_dir)[:20])
except Exception as e:
    print("model dir err", e)
```