```python
import numpy as np, json
from collections import defaultdict
ids = [it['id'] for it in json.load(open('tf_items.json'))]
gold = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l)
    if r['id'] in set(ids):
        gold[r['id']] = r
lp = np.load('fwd_2/token_logprobs.npy')
meta = json.load(open('fwd_2/meta.json'))
ntok = meta['n_tokens']
by = defaultdict(list)
for i, iid in enumerate(ids):
    L = ntok[i]
    by[gold[iid]['language']].append(np.nansum(lp[i,:L-1])/(L-1))
for lang, v in sorted(by.items(), key=lambda kv: np.mean(kv[1])):
    print(lang, round(np.mean(v),3), len(v))
```