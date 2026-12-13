```python
import json, os
print(os.getcwd(), os.listdir('.'))
with open('$WSP_ROOT/models/Qwen3-8B/config.json') as f:
    cfg=json.load(f)
print(json.dumps(cfg, indent=1))
```