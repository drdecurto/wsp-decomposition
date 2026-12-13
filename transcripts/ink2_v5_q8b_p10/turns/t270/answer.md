```python
import json, math
import numpy as np
# Load topk info and check whether gold-token probability can be recovered: we need completion token ids.
# We can tokenize the gold completion with tok? The chat template's completion part — the evaluation uses the chat template with thinking disabled; items' token stream = prompt tokens + completion tokens.
# Try: encode gold response text with the chat template via tok? tok is a raw tokenizer; we can test encode(gold_text) and match against n_tokens? Risky but worth checking lengths.
items = json.load(open('tf_items.json'))
meta = json.load(open('fwd_2/meta.json'))
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
i = 0
p = prac[items[0]['id']]
enc = tok.encode(p['gold_response'])
print('gold enc len', len(enc.ids), 'total tokens', meta['n_tokens'][0])
```