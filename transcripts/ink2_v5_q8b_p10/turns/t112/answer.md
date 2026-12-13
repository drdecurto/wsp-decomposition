```python
# Reconstruct prompt token lengths and locate low-logprob gold tokens within completions.
import json, collections, math
import numpy as np
from tokenizers import Tokenizer
tok=Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')
items=json.load(open('tf_items.json'))
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
by_id={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); by_id[r['id']]=r
tl=np.load('fwd_2/token_logprobs.npy')
top_ids=np.load('fwd_2/topk_ids.npy')
top_lp=np.load('fwd_2/topk_logprobs.npy')
# build prompt text via chat template manually? Use tokenizer's chat template if available.
import tokenizers
print('has chat_template', tok.chat_template is not None if hasattr(tok,'chat_template') else 'n/a')
```