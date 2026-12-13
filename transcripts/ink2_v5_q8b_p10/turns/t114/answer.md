```python
# Apply eval chat template to reconstruct texts and locate completion token positions.
from tokenizers import Tokenizer
import json, numpy as np, re, math
tok=Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')
tc=json.load(open('$WSP_ROOT/models/Qwen3-8B/tokenizer_config.json'))
template=tc['chat_template']
print(template[-1500:])
```