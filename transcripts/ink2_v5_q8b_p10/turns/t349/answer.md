```python
# Analyze gold logprob per problem; find lowest-mean-logprob problems
import numpy as np, json
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
lp = np.load(work+'/fwd_2/token_logprobs.npy')
meta = json.load(open(work+'/fwd_2/meta.json'))
ntok = meta['n_tokens']
rows = [json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
by_id = {r['id']: r for r in rows}
items = json.load(open(work+'/tf_items.json'))
ids = [it['id'] for it in items]
gen = {json.loads(l)['id']: json.loads(l) for l in open(work+'/gen_1.jsonl')}
print('n items', len(ids))
mean_lp = []
for i,n in enumerate(ntok):
    mean_lp.append(np.nanmean(lp[i,:n-1]))
mean_lp = np.array(mean_lp)
order = np.argsort(mean_lp)
for i in order[:15]:
    r = by_id[ids[i]]
    g = gen.get(ids[i])
    print(round(mean_lp[i],3), r['family'], r['language'], r['view'], 'fail=' + str(g['failure'] if g else None), ids[i])
```