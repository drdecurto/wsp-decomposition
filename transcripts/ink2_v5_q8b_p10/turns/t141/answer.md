```python
import numpy as np, json
ids = json.load(open('tf_items.json'))
ids = [it['id'] for it in ids]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    if r['id'] in set(ids):
        gold[r['id']] = r
# sum gold completion logprob per item, find weakest tokens
lp = np.load('fwd_2/token_logprobs.npy')
meta = json.load(open('fwd_2/meta.json'))
ntok = meta['n_tokens']
worst = []
for i, iid in enumerate(ids):
    L = ntok[i]
    vals = lp[i, :L-1]
    worst.append((np.nansum(vals), iid))
worst.sort()
for s, iid in worst[:15]:
    g = gold[iid]
    print(round(s,1), iid, g['family'], g['view'], g['language'])
```