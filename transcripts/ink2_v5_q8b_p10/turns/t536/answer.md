```python
import json, os
cfg = json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
print(list(cfg.keys()))
tmpl = cfg.get('chat_template')
print(tmpl)
```