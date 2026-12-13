```python
import numpy as np, json
tl = np.load('fwd_2/token_logprobs.npy')
tk = np.load('fwd_2/topk_ids.npy')
tlp = np.load('fwd_2/topk_logprobs.npy')
meta = json.load(open('fwd_2/meta.json'))
items = json.load(open('tf_items.json'))
prac = {}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r = json.loads(l); prac[r['id']] = r
ROWS = [json.loads(l) for l in open('gen_1.jsonl')]
per_id = {r['id']: r for r in ROWS}
# decode each gold completion, compute per-token stats and identify positions where gold token is not top-1
summary = []
for i, it in enumerate(items):
    pid = it['id']
    p = prac[pid]
    L = meta['n_tokens'][i]
    # Build the completion token ids by re-tokenizing? We don't have direct ids of completion; instead use meta note: token_logprobs[i,t] = log p(token t+1 | tokens <= t)
    # We need completion token ids: approximate by encoding the gold text? Risky. Instead compute mean/min stats only.
    lp = tl[i, :L-1]
    summary.append((pid, float(np.nanmean(lp)), float(np.nanmin(lp))))
print('done', len(summary))
# compare gold mean logprob by family/view
from collections import defaultdict
agg = defaultdict(list)
for pid, m, mn in summary:
    p = prac[pid]; agg[p['family']].append(m); agg['view:'+p['view']].append(m)
for k, v in sorted(agg.items()):
    print(k, round(np.mean(v),3), len(v))
```