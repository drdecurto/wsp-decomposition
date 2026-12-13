Recovered the full previous-session picture. The key insight so far: the model often computes the right value but writes a **float-repr decimal** (`8502.555555555556`) instead of the exact fraction (`76523/9`). Critically, for `8502.55…` the integer part `8502` is *already wrong* as a numerator — so a token-level `'/'`-bias at the `.`-decision can't fix those rows; the **representation mode must be flipped before the first digit**. Pass 2's `pool='last'` hidden states at `prevalue`/`intpart` positions (for both decimal-writing failing rows and fraction-writing correct rows) let me test whether that mode is a linear, pushable direction. Let me analyze `fwd_2` deeply:```python
# STEP C: fwd_2 deep dive - token alignment, decision-position stats, gold-fraction acceptance, mode separability
import json, numpy as np, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
F2=W+'/fwd_2'
meta=json.load(open(F2+'/meta.json')); nt=meta['n_tokens']
items=json.load(open(W+'/tf1_items.json'))
tl=np.load(F2+'/token_logprobs.npy'); tki=np.load(F2+'/topk_ids.npy'); tkl=np.load(F2+'/topk_logprobs.npy')
H36=np.load(F2+'/hidden_L36.npy'); H32=np.load(F2+'/hidden_L32.npy')
print('shapes tl,tki,tkl,H36,H32:',tl.shape,tki.shape,tkl.shape,H36.shape,H32.shape)
print('n items',len(items),'n_texts',meta['n_texts'])
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]; byg={g['id']:g for g in G}
t2=json.load(open(W+'/tf2_items.json'))
print('TF2 n=%d'%len(t2),'tags:',dict(collections.Counter(i['tag'].split('|')[0] for i in t2)))
print('TF2 item0:',{k:str(v)[:100] for k,v in t2[0].items()})
dec=tok.decode
def top_at(i,t,k=6):
    ids=tki[i,t]; lps=tkl[i,t]
    return [(dec([int(x)]),round(float(l),2)) for x,l in zip(ids[:k],lps[:k])]
# calibrate decision index on a prevalue and an intpart item
pv=[i for i,it in enumerate(items) if it['tag'].startswith('prevalue')][:3]
ip=[i for i,it in enumerate(items) if it['tag'].startswith('intpart')][:3]
for i in pv+ip:
    n=nt[i]
    print('CAL',items[i]['tag'][:22],'n',n,'n-1:',top_at(i,n-1,4),'n-2:',top_at(i,n-2,4))
```
