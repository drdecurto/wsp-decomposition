```python
import numpy as np, json
tl = np.load('fwd_2/token_logprobs.npy')   # [151, 413] log p(token t+1 | <=t)
tk = np.load('fwd_2/topk_ids.npy')          # [151, 414, 20]
meta = json.load(open('fwd_2/meta.json'))
items = json.load(open('tf_items.json'))
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
n = len(items)
# basic stats: mean gold logprob per text
toklogprob_mean = []
for i in range(n):
    L = meta['n_tokens'][i]
    toklogprob_mean.append(np.nanmean(tl[i, :L-1]))
print('mean gold logprob per text: min/median/max', np.min(toklogprob_mean), np.median(toklogprob_mean), np.max(toklogprob_mean))
# lowest-confidence texts
order = np.argsort(toklogprob_mean)
for i in order[:10]:
    it = items[i]; p = prac[it['id']]
    print(i, round(toklogprob_mean[i],3), p['family'], p['view'], p['language'], p['id'])
```