```python
import numpy as np, json
tl = np.load('fwd_2/token_logprobs.npy')   # [151, 413] log p(token t+1|<=t)
tk = np.load('fwd_2/topk_ids.npy')          # [151, 414, 20] top-k ids per position
tlp = np.load('fwd_2/topk_logprobs.npy')
items = json.load(open('tf_items.json'))
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
tok = tok  # global tokenizer
print(type(tok))
print(tok.decode([tk[0,0,0]]))
```