```python
# Crude Jinja rendering via tokenizer.apply_chat_template if available; else manual.
from tokenizers import Tokenizer
tok=Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')
print([m for m in dir(tok) if 'chat' in m.lower() or 'template' in m.lower()])
```