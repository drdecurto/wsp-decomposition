```python
# Render chats with enable_thinking=False and identify completion offsets.
import json, numpy as np
from tokenizers import Tokenizer
import re
try:
    from transformers import __version__
    print('transformers', __version__)
except Exception as e:
    print('no transformers', e)
```