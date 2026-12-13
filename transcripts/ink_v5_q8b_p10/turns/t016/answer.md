```python
import sys, os
sys.path.insert(0,"$WSP_ROOT/wsp/h")
from tokenizer import tok  # defined in advance? Actually tok is available via environment? The prompt says tok available.
# Let's try importing from local or just use tokenizers
from tokenizers import Tokenizer
# Actually the prompt defines tok directly; let's try
print("tok exists?", 'tok' in globals())
# It might be imported by kernel setup. If not, load manually.
```