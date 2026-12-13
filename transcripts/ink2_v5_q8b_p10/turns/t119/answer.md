```python
# Diagnose tokenization mismatch between manual render and harness.
import json
from tokenizers import Tokenizer
import numpy as np
tok=Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')
prac='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
by_id={}
with open(prac) as f:
    for line in f:
        r=json.loads(line); by_id[r['id']]=r
items=json.load(open('tf_items.json'))
meta=json.load(open('fwd_2/meta.json')); n_tokens=meta['n_tokens']
def render(r):
    msgs=r['prompt']
    s='<|im_start|>system\n'+msgs[0]['content']+'<|im_end|>\n'
    s+='<|im_start|>user\n'+msgs[1]['content']+'<|im_end|>\n'
    s+='<|im_start|>assistant\n<think>\n\n</think>\n\n'
    return s
for i in range(5):
    r=by_id[items[i]['id']]
    prompt=render(r)
    ip=tok.encode(prompt).ids; iff=tok.encode(prompt+r['gold_response']).ids; ig=tok.encode(r['gold_response']).ids
    print(i, 'meta', n_tokens[i], 'prompt', len(ip), 'full', len(iff), 'prompt+gold', len(ip)+len(ig))
```