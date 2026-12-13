```python
import json
cfg=json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
print(list(cfg.keys()))
print(cfg.get('chat_template','')[:1500])
```