```python
# We need the chat template to reconstruct token sequences exactly as the teacher-forced pass saw them.
# Check tokenizer_config for the chat template
import json
cfg = json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
print(cfg.get('chat_template', 'NONE')[:2000])
print('keys', list(cfg.keys()))
```